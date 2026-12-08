// v1.27 · 8 个 Worker 动态页的 SEO 单一数据源。
// tools/build_seo.py 用本文件同源生成 8 个静态壳；壳只是占位文件，
// 不是线上输出：线上由 src/index.js:199 起的 seoOverride 逐项覆盖
// （title / description / og / twitter 用 seo.title、seo.desc，
// og:image 按 seo.ogImage 换成各页专属图；壳的 og:image 固定
// https://hub.piccalc.com/og.png）。壳的 LD 也是壳自有变体
// （Organization / WebSite 的 url = 页面 canonical，带 email
// akk@dds.lxi.be）；线上 ldFor() 的 url = 首页、无 email。
// 前车之鉴：v1.70 发现 /zh/network/webrtc/ 中文壳的 meta 描述曾被
// 截断为 80 字，线上一直是完整 88 字——壳与线上输出并不逐字一致。
export const DYNAMIC_SEO = {
  "/dns/": {
    "title": "DNS Lookup: A, AAAA, MX, TXT and CNAME | Doviren",
    "desc": "Free DNS lookup for any domain. Check A, AAAA, MX, TXT, CNAME and NS records, see the answering IPs, TTL and country, and read the raw result.",
    "name": "DNS Lookup",
    "lang": "en",
    "ogImage": "/shots/og/dns-en.png"
  },
  "/zh/dns/": {
    "title": "域名DNS解析查询 — A、AAAA、MX、TXT、CNAME | Doviren",
    "desc": "免费查询任意域名的 DNS 记录：A、AAAA、MX、TXT、CNAME、NS，列出应答 IP、TTL 与归属地，并给出原始结果，方便自己复核一次。",
    "name": "域名DNS解析查询",
    "lang": "zh-CN",
    "ogImage": "/shots/og/dns-zh.png"
  },
  "/network/": {
    "title": "IP Lookup — Public IP, Attribution & WebRTC | Doviren",
    "desc": "See your public IP, its offline attribution and the WebRTC candidates your browser exposes. Three separate readings, no guessed values, no stored visit data.",
    "name": "IP Lookup",
    "lang": "en",
    "ogImage": "/shots/og/network-en.png"
  },
  "/network/ip/": {
    "title": "What Is My IP? Residential or Datacenter Check | Doviren",
    "desc": "What is my IP? Check any IPv4 or IPv6 address for country, ASN and operator, and whether it looks residential, datacenter or mobile. No logs, no sign-up.",
    "name": "IP Lookup",
    "lang": "en",
    "ogImage": "/shots/og/network-ip-en.png"
  },
  "/network/webrtc/": {
    "title": "WebRTC Leak Test — Check IP Exposure | Doviren",
    "desc": "Run a WebRTC leak test to see which ICE candidate addresses your browser exposes. Explains host, srflx, relay and mDNS .local results; no data is stored.",
    "name": "WebRTC Leak Test",
    "lang": "en",
    "ogImage": "/shots/og/webrtc-en.png"
  },
  "/zh/network/": {
    "title": "IP 查询 — 公网 IP、归属与 WebRTC | Doviren",
    "desc": "一次看清公网 IP、该地址段的离线归属字段，以及浏览器通过 WebRTC 给出的候选地址。三项读数来源不同、分开呈现，缺值不补猜，也不留存访问记录。",
    "name": "IP 查询",
    "lang": "zh-CN",
    "ogImage": "/shots/og/network-zh.png"
  },
  "/zh/network/ip/": {
    "title": "我的 IP 地址查询 — 家宽/机房检测与归属 | Doviren",
    "desc": "我的 IP 是什么？查任意 IPv4/IPv6 的国家、地区、ASN 与运营商，并判断疑似家宽、机房或移动网络，给出不打分的风险提示。",
    "name": "我的 IP 地址查询",
    "lang": "zh-CN",
    "ogImage": "/shots/og/network-ip-zh.png"
  },
  "/zh/network/webrtc/": {
    "title": "WebRTC 泄露检测 — 暴露的 IP | Doviren",
    "desc": "检测浏览器通过 WebRTC 暴露了哪些 ICE 候选地址，讲清 host、srflx、relay 与 mDNS .local 的区别，以及为什么有时无法判定；检测不留存数据。",
    "name": "WebRTC 泄露检测",
    "lang": "zh-CN",
    "ogImage": "/shots/og/webrtc-zh.png"
  }
};

export function ldFor(path, seo) {
  const H = "https://hub.piccalc.com";
  const canon = H + path;
  const zh = seo.lang === "zh-CN";
  const graph = [
    {"@type":"Organization","@id":H+"/#org","name":"Doviren","url":H+"/"},
    {"@type":"WebSite","@id":H+"/#website","name":"Doviren","url":H+"/",
     "inLanguage":zh?"zh-CN":"en","publisher":{"@id":H+"/#org"}},
    {"@type":"WebApplication","@id":canon+"#app","name":seo.name,"url":canon,
     "description":seo.desc,"inLanguage":zh?"zh-CN":"en",
     "applicationCategory":"UtilitiesApplication","operatingSystem":"Any",
     "isPartOf":{"@id":H+"/#website"},"publisher":{"@id":H+"/#org"}},
    {"@type":"BreadcrumbList","@id":canon+"#breadcrumb","itemListElement":[
      {"@type":"ListItem","position":1,"name":zh?"首页":"Home","item":H+"/"},
      {"@type":"ListItem","position":2,"name":seo.name,"item":canon}
    ]}
  ];
  return JSON.stringify({"@context":"https://schema.org","@graph":graph}).replace(/</g,"\\u003c");
}
