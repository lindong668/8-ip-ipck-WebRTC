// 8号 h20 · IP 归属（统一数据源）
//   本机模式与「输入任意 IP」模式，全部只读随站部署的 DB-IP Lite 离线库。
//   Cloudflare 边缘只提供 cf-connecting-ip 这一个「本次连接的 IP 字符串」；
//   request.cf 里的 country / region / city / asn / asOrganization / timezone 一律
//   不参与归属判断 —— 那是连接侧路由视图，实测 ASN 与 IP 段注册归属不一致。
//   两路现在共用同一个 fromLibrary()，不会出现两个 ASN。
//   零外网、零第三方、零日志；缺值明写缺失，绝不编造近似值。
import { lookup, libMeta, ipKind, normalizeIp, ATTRIBUTION } from './geodb.js';

export const IP_SOURCE = 'DB-IP Lite offline library (local read, no external request)';
export const LOOKUP_SOURCE = IP_SOURCE;
export const IP_LIB_VERSION_FALLBACK = 'DB-IP Lite offline library not loaded (version unknown)';

const FIELD_KEYS = ['country', 'region', 'city', 'asn', 'isp', 'networkType', 'tz', 'colo'];

function emptyFields() {
  return { country: null, region: null, city: null, asn: null, isp: null, networkType: null, networkConfidence: null, networkRisk: null, tz: null, colo: null };
}

// 网络类型启发式分类：只用离线库已有的 ASN + 组织名，不接外部接口、不打纯净度分。
// 结果是推断而非事实：家宽代理、机房转售等情形可能误判，故展示层一律写「疑似」。
const DATACENTER_ASNS = new Set([
  16509, 14618, 15169, 396982, 8075, 13335, 20940, 54113, 14061, 16276,
  24940, 63949, 20473, 9009, 60068, 49392, 31898, 45102, 37963, 45090,
  132203, 133478, 43515, 32934, 714, 6185, 35994, 21859, 12876, 51167, 35540, 29802, 36352, 46562, 55286,
]);
const MOBILE_ASNS = new Set([9808, 56040, 56041, 56042, 56044, 56046, 56047, 56048]);
const DATACENTER_ORG = [
  'amazon', 'google', 'microsoft', 'meta platforms', 'facebook', 'cloudflare', 'akamai', 'fastly',
  'digitalocean', 'ovh', 'hetzner', 'linode', 'vultr', 'oracle cloud',
  'alibaba cloud', 'aliyun', 'tencent cloud', 'baidu cloud', 'huawei cloud',
  'ucloud', 'contabo', 'leaseweb', 'choopa', 'm247', 'cdn77', 'scaleway', 'tencent',
  'huawei', 'ibm cloud', 'ntt america', 'zayo', 'equinix', 'colt', 'larus', 'seacom', 'dimension data', 'hurricane electric', 'datacamp', 'cloud', 'host', 'server',
  'data center', 'datacenter', 'vps',
];
const MOBILE_ORG = [
  'china mobile', 'cmcc', 'mobile communications', 'wireless', 'cellular',
  't-mobile', '中国移动', 'docomo', 'true move', 'vodacom', 'turkcell', 'cell c', 'safaricom', 'telkomsel', 'telekomunikasi selular', 'mobile communication company', 'ooredoo', 'mtn', 'free mobile', 'iran cell', 'megafon', 'scancom', 'mobinil', 'mobile services',
];
const RESIDENTIAL_ORG = [
  'china telecom', 'chinanet', 'china unicom', 'unicom', '中国电信', '中国联通',
  'comcast', 'charter communications', 'spectrum', 'at&t', 'verizon', 'centurylink',
  'frontier communications', 'cox communications', 'rogers', 'bell canada', 'telus',
  'british telecom', 'virgin media', 'sky broadband', 'orange', 'deutsche telekom',
  'vodafone', 'telefonica', 'kddi', 'ntt communications', 'softbank', 'sk broadband',
  'korea telecom', 'broadband', 'cable', 'telecom', 'communications',
  'sfr', 'uninet', 'telstra', 'lg powercomm', 'lg dacom', 'tim s/a', 'free sas',
  'vnpt', 'te-as', 'wind tre', 'kpn', 'turk telekom', 'sky uk', 'telia', 'tele2',
  'etisalat', 'bharat sanchar', 'bsnl', 'fastweb', 'itissalat', 'singtel', 'optus',
  'tdc', 'viettel', 'claro', 'jcom', 'internet initiative japan', 'comcel', 'rcn',
  'telekomunikasi indonesia', 'telenor', 'reliance jio', 'proximus', 'biglobe',
  'swisscom', 'bharti airtel', 'airtel', 'brightspeed', 'arteria', 'pccw',
  'total access communication', 'true internet', 'tot public', 'sify', 'tikona',
  'lg hellovision', 'gehua catv', 'digi romania', 'spark new zealand', 'zain',
  'omantel', 'tpg internet', 'telkom', 'taiwan fixed network', 'fiber', 'fibre',
  'internet service', 'internet services', 'isp', 'dsl', 'telekom', 'telefon',
  'tm technology', 'optage', 'philippine long distance', 'videotron', 'a1 telekom',
  'cantv', 'v tal', 'telenet', 'sunrise', 'telmex', 'dna oyj', 'odido', 'meo -',
  '1&1', 'vimpelcom', 'o2 czech', 'mts pjsc', 'superonline', 'linkdotnet', 'wana corporate', 'asahi net', 'axtel', 'netia', 'liberty global', 'viasat', 'vocus', 'eircom', 'lyse tele', 'breezeline', 'vivacom', 'globalconnect', 'digital united', 'nos comunicacoes', 'banda ancha', 'cellcom', 'allstream',
];
const ENTERPRISE_ORG = [
  'department of defense', 'dod network', 'university', 'college', 'education',
  'research network', 'academic network', 'bank', 'ministry', 'government',
  'hospital', 'mercedes-benz', 'ford motor', 'eli lilly', 'procter', 'headquarters',
  'national institute', 'research organization', 'surf b.v.', 'jisc', 'tanet',
  'forschungsnetz', 'ripe network', 'usda', 'consortium garr', 'renater',
  'merit network', 'universitaet', 'department', 'commission', 'wal-mart', 'fujitsu', 'samsung', 'cisco', 'schlumberger', 'rtx corporation', 'avaya', 'national aeronautics', 'cenic', 'china networks inter-exchange',
];
export function classifyNetwork(asn, org, asnCategory) {
  const num = Number(String(asn || '').replace(/^AS/i, ''));
  const name = String(org || '').toLowerCase();
  if (DATACENTER_ASNS.has(num)) return { type: 'datacenter', confidence: 'high', basis: 'asn', risk: 'higher' };
  if (MOBILE_ASNS.has(num)) return { type: 'mobile', confidence: 'high', basis: 'asn', risk: 'medium' };
  if (name && DATACENTER_ORG.some(function (k) { return name.indexOf(k) >= 0; }))
    return { type: 'datacenter', confidence: 'medium', basis: 'org', risk: 'higher' };
  if (name && MOBILE_ORG.some(function (k) { return name.indexOf(k) >= 0; }))
    return { type: 'mobile', confidence: 'medium', basis: 'org', risk: 'medium' };
  if (name && ENTERPRISE_ORG.some(function (k) { return name.indexOf(k) >= 0; }))
    return { type: 'enterprise', confidence: 'medium', basis: 'org', risk: 'medium' };
  if (name && RESIDENTIAL_ORG.some(function (k) { return name.indexOf(k) >= 0; }))
    return { type: 'residential', confidence: 'medium', basis: 'org', risk: 'lower' };
  // 互补兜底：现有规则判不出时，用 ipverse/as-metadata（CC0）的 ASN 类别。
  // 现有规则优先，避免该库把 Google Ireland 标成 business 这类误判覆盖机房结论。
  if (asnCategory === 'hosting') return { type: 'datacenter', confidence: 'medium', basis: 'asn-category', risk: 'higher' };
  if (asnCategory === 'isp') return { type: 'residential', confidence: 'medium', basis: 'asn-category', risk: 'lower' };
  if (asnCategory === 'business' || asnCategory === 'education_research' || asnCategory === 'government_admin')
    return { type: 'enterprise', confidence: 'medium', basis: 'asn-category', risk: 'medium' };
  return { type: 'unknown', confidence: 'low', basis: 'none', risk: 'unknown' };
}

// ipverse/as-metadata ASN 类别表（CC0，随站部署在 assets/asn-category.json（geo 目录会被月度 workflow 整目录重建，勿放回））。
let ASN_CATEGORY_CACHE = null;
async function asnCategoryOf(asn, env) {
  const num = Number(String(asn || '').replace(/^AS/i, ''));
  if (!num || !env || !env.ASSETS || typeof env.ASSETS.fetch !== 'function') return null;
  try {
    if (!ASN_CATEGORY_CACHE) {
      let r = await env.ASSETS.fetch(new Request('https://ipckit.assets/asn-category.json'));
      if (!r.ok) r = await env.ASSETS.fetch(new Request('https://ipckit.assets/geo/asn-category.json'));
      if (!r || !r.ok) return null;
      const j = await r.json();
      const m = new Map();
      for (const k of Object.keys(j)) for (const a of j[k]) m.set(a, k);
      ASN_CATEGORY_CACHE = m;
    }
    return ASN_CATEGORY_CACHE.get(num) || null;
  } catch (_) { return null; }
}

function attribution() {
  return {
    label: ATTRIBUTION.label,
    url: ATTRIBUTION.url,
    license: ATTRIBUTION.license,
    licenseUrl: ATTRIBUTION.licenseUrl,
    geonamesUrl: ATTRIBUTION.geonamesUrl,
    modified: ATTRIBUTION.modified,
    persistent: true,
  };
}

function libVersionOf(lib) {
  return lib.status === 'ready'
    ? 'DB-IP Lite ' + (lib.version || lib.buildMonth || 'unknown') + ' (fetched ' + (lib.fetchedAt || 'unknown') + ', ' + lib.from + ')'
    : IP_LIB_VERSION_FALLBACK;
}

function precision() {
  return {
    country: 'IP-range registration, library field',
    region: 'IP-range registration, library field; absent for some ranges',
    asn: 'IP-range registration, autonomous system of the announcing network',
    city: 'library estimate, not exact physical location; emitted when the library provides it',
    tz: 'library timezone field; absent for some ranges',
    networkType: 'heuristic inference from ASN and organisation name only; not a purity score',
  };
}

function rules(mode) {
  return {
    input: mode === 'manual' ? 'user-supplied string, validated as IPv4 or IPv6' : 'cf-connecting-ip header only',
    lookup: 'local offline index only (static library files deployed with the site)',
    dataSource: 'DB-IP Lite offline library only; Cloudflare edge GeoIP metadata is NOT used for attribution',
    edgeAttributionUsed: false,
    trust: 'cf-connecting-ip only (X-Forwarded-For / X-Real-IP ignored as forgeable)',
    thirdPartyEgress: false,
    serverLogs: false,
    queryHistory: 'none — the queried IP is never stored or logged',
    subjectOnly: true,
    storage: 'none (no visitor data, no D1, response Cache-Control: no-store)',
    offlineLibrary: 'static library files deployed with the site; read-only at runtime',
    note: 'Results describe the IP range, not a person. Missing values are reported as missing; no approximate value is generated. Library rows are never fabricated.',
  };
}

async function fromLibrary(ip, env, mode, ipVersion, pre) {
  const lib = await libMeta(env);
  const base = {
    ip: ip,
    queryIp: ip,
    fields: emptyFields(),
    missing: FIELD_KEYS.slice(),
    source: LOOKUP_SOURCE,
    libVersion: libVersionOf(lib),
    lib: lib,
    secondary: null,
    crossCheck: { state: 'unified', diffs: [] },
    observedAt: new Date().toISOString(),
    precision: precision(),
    queryMode: mode,
    ipVersion: ipVersion,
    dataSource: 'DB-IP Lite offline library only (unified for self + manual)',
    edgeAttributionUsed: false,
    attribution: attribution(),
    rules: rules(mode),
    status: 'ok',
  };
  if (pre) return Object.assign(base, pre);
  if (ip == null) {
    return Object.assign(base, {
      status: 'no-ip',
      message: 'This request carried no connecting-IP header. No IP was looked up.',
    });
  }
  if (lib.status !== 'ready') {
    return Object.assign(base, {
      status: 'lib-not-loaded',
      message: 'Offline DB-IP Lite library is not loaded, so this IP cannot be looked up. Run the monthly rebuild workflow once; no value has been fabricated.',
    });
  }
  const hit = await lookup(ip, env);
  if (!hit) {
    return Object.assign(base, {
      status: 'no-row',
      message: 'No public attribution row covers this address in the loaded library build. Reserved, private or newly allocated ranges commonly have no row.',
    });
  }
  const network = classifyNetwork(hit.asn, hit.org, await asnCategoryOf(hit.asn, env));
  const fields = {
    country: hit.country || null,
    region: hit.region || null,
    city: hit.city || null,
    asn: hit.asn || null,
    isp: hit.org || null,
    networkType: network.type,
    networkConfidence: network.confidence,
    networkRisk: network.risk,
    tz: hit.tz || null,
    colo: null,
  };
  return Object.assign(base, {
    status: 'ok',
    fields: fields,
    secondary: hit,
    missing: FIELD_KEYS.filter(function (k) { return fields[k] == null || fields[k] === ''; }),
    message: 'Local library row found. Values describe the IP range, not the person using it.',
  });
}

// 本机检测：拿边缘给的 IP 字符串，再用同一个离线库查它。
export async function readIpInfo(request, env) {
  const ip = request.headers.get('cf-connecting-ip') || null;
  const ver = ip ? (ip.indexOf(':') >= 0 ? 6 : 4) : null;
  return fromLibrary(ip, env, 'self', ver, null);
}

// 输入任意 IP：与本机模式完全同一套库、同一套字段。
export async function readArbitraryIp(rawIp, env) {
  const kind = ipKind(rawIp);
  if (!kind) {
    return fromLibrary(null, env, 'manual', null, {
      status: 'invalid',
      message: 'Not a valid IPv4 or IPv6 address. Nothing was looked up.',
    });
  }
  return fromLibrary(normalizeIp(rawIp), env, 'manual', kind, null);
}
