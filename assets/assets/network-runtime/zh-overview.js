var __name = function (f, n) { try { Object.defineProperty(f, 'name', { value: n, configurable: true }); } catch (e) {} return f; };
var __defProp = function (o, k, d) { try { return Object.defineProperty(o, k, d); } catch (e) { return o; } };
var __defNormalProp = function (o, k, v) { try { o[k] = v; } catch (e) {} return o; };
var __publicField = function (o, k, v) { try { o[k] = v; } catch (e) {} return o; };
var __accessCheck = function () {};
var __copyProps = function (a, b) { try { return Object.assign(a, b); } catch (e) { return a; } };
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __spreadValues = function (a, b) { try { return Object.assign({}, a, b); } catch (e) { return a; } };
var __spreadArray = function (a, b) { try { return a.concat(b); } catch (e) { return a; } };
window.IPCK_I18N = {"diag.scriptError":"页面脚本异常：{err}","shell.brand":"Doviren","shell.tagline":"网络状态与域名解析查询，不留日志","shell.nav.dashboard":"总览","shell.nav.network":"IP 归属","shell.nav.rtc":"WebRTC 泄露","shell.nav.about":"关于本站","shell.nav.privacy":"隐私政策","shell.nav.terms":"使用条款","shell.nav.rights":"数据权利","shell.nav.history":"历史记录","shell.nav.settings":"设置","shell.run":"开始检测","shell.running":"检测中…","shell.checking":"正在检测…","shell.waiting":"等待检测 · 未发起任何请求","shell.source":"数据源","shell.lib":"库版本","shell.observed":"观测时间","shell.langSwitch":"English","shell.foot":"","diag.idle":"尚未检测","diag.edgeOk":"✓ 检测完成（本次连接）","diag.edgeMissing":"未取得本次连接 IP，请稍后重试","diag.apiDown":"服务暂时不可用，请稍后重试","diag.apiTimeout":"首次检测需加载离线库，已自动重试；若仍无结果请再点一次检测","diag.renderFail":"结果显示异常，请刷新重试","diag.enhancedFallback":"✓ 检测完成","ip.crossField":"字段","ip.crossEdge":"连接侧（不参与归属）","ip.crossLibrary":"离线库","diag.jsBroken":"页面加载未完成，请刷新重试","ov.title":"IP 查询","ov.subtitle":"查看本次连接的公网 IP 与公开归属信息，并列出浏览器本次收集实际产生的候选地址","ov.ip":"IP 地址","ov.country":"国家","ov.region":"地区","ov.asn":"ASN","ov.isp":"运营商","ov.networkType":"网络类型","ov.networkType.residential":"疑似家宽","ov.networkType.datacenter":"疑似机房","ov.networkType.mobile":"疑似移动网络","ov.networkType.enterprise":"疑似企业/机构","ov.networkType.unknown":"未知","ov.networkRisk":"风险提示","ov.networkRisk.lower":"较低（家宽通常更干净）","ov.networkRisk.medium":"中等（移动/企业网络多为共享出口）","ov.networkRisk.higher":"较高（机房 IP 易被风控）","ov.networkRisk.unknown":"未知（无法判断）","ov.tz":"时区","ov.sectionIp":"IP 归属","ov.sectionRtc":"WebRTC 检测详情（ICE候选地址列表）","ov.empty":"尚未检测。点击「开始检测」后，此处只显示真实观测到的数值。","ip.title":"IP 归属查询","ip.subtitle":"本机 IP 或你输入的 IPv4 / IPv6 的公开归属信息；查询在本页完成，输入的地址不会发送给其它网站","ip.label":"当前公网 IP","ip.field.country":"国家","ip.field.region":"地区","ip.field.city":"城市（库估计）","ip.field.asn":"ASN","ip.field.isp":"运营商","ip.field.tz":"时区","ip.methodTitle":"关于本次查询","ip.method1":"你输入的 IP 只用于本次归属查询，不会上传给其它网站，也不会用于广告或画像。","ip.method2":"国家 / 地区 / ASN / 运营商是该 IP 段公开的归属信息，描述的是地址段，不是个人身份。","ip.method3":"没有对应记录的字段不会显示，也不填近似值；结果仅供自查参考。","ip.method4":"","ip.precisionBody":"精度说明：国家 / ASN / 运营商为库映射字段；地区仅在该 IP 段的库记录有值时出现；库没有的列整块不显示，不填近似值。离线库未加载时如实写「版本未知」。","ip.apiUnreachableTitle":"暂时无法完成检测","ip.apiUnreachableBody":"首次查询正在加载离线库，已自动重试；若仍无结果请再点一次检测。本页不会编造查询结果。","ip.edgeMissingTitle":"未取得本次连接 IP","ip.edgeMissingBody":"当前请求未取得本次连接 IP，请稍后重试；本页不会编造查询结果。","ip.unified":"","ip.crossMatch":"库字段一致：本机与输入模式命中同一份离线库","ip.crossMismatch":"库内字段不一致：已逐项列出，不替你选一个","ip.crossNone":"离线库未加载 · 本次不返回归属（版本未知）","ip.crossNoneBody":"DB-IP Lite 离线库随本站提供并定期更新；版本号与观测时间会显示在这里。未加载期间绝不编造库值。","ip.libMissing":"离线库未加载 · 版本未知","ip.libReady":"","rtc.title":"WebRTC 泄露查询","rtc.subtitle":"了解浏览器可能向页面提供哪些候选地址，以及如何与本次连接出口逐项核对","rtc.col.type":"类型","rtc.col.address":"地址","rtc.col.network":"网络","rtc.col.status":"状态","rtc.public":"公网反射","rtc.publicHost":"本机公网","rtc.private":"内网","rtc.notExposed":"浏览器未暴露","rtc.unsupported":"本浏览器未开放候选地址收集接口，本次无法列举；可查看下方方法与精度说明。","rtc.methodTitle":"原理与结果怎么读","rtc.runNotice":"提示：点击「开始检测」，即表示您明确同意本工具读取您的公网IP、WebRTC网络候选地址用于本机网络状态自查；所有检测获取的数据仅在当前浏览器页面展示，不会上传存储至服务器。本页还会在浏览器本地保存上一次观测到的公网地址，供复测时对照，清除本站站点数据即可删除。","rtc.method1":"仅在点击「开始检测」后创建多组 RTCPeerConnection，并发连接多个公共 STUN 端点（不同域名与端口），从 onicecandidate 读取本次实际产生的候选地址；不申请摄像头、麦克风权限。点击即表示你已同意按钮下方公示的处理范围。","rtc.method2":"现代浏览器会把 host 内网地址替换成以 .local 结尾的临时名称；内网地址与临时名称都不计入比对，拿不到就明写「浏览器未暴露」，不猜 192.168.x。","rtc.method3":"只陈述本次观测：把 srflx 公网反射地址与 host 公网地址按 IPv4 / IPv6 分别与本次连接出口比对，禁止跨版本混比。任一同版本公网地址与出口不一致，判为「检测到 WebRTC 泄露」；全部一致，判为「未检测到 WebRTC 泄露」。","rtc.method4":"一个端点没应答不代表整条路径没应答，所以多端点并发探测；relay 是 TURN 中继地址，只在表格展示，不参与判定。若一组公网候选都没收到，或缺少同版本出口，本次只能写「无法判定是否泄露」，不会硬给结论。","rtc.precisionBody":"结果只列出浏览器本次实际提供的候选地址；判定依据是公网候选与同版本连接出口的逐项比对，relay 不参与，零候选不补猜。有不同地址就报泄露，一致就报未检测到泄露，拿不到地址就报无法判定。","state.observed":"真实观测到","state.notExposed":"浏览器未暴露","state.noLibField":"库无此列","state.leak":"检测到泄露","state.private":"私有","state.secure":"正常","common.error":"采集失败，请重试","common.retry":"重试","common.404":"页面不存在","common.backHome":"返回总览","privacy.title":"隐私政策与数据处理说明","privacy.subtitle":"按 GDPR Art.13 逐项告知 · 适用于本站当前已启用的 IP 查询","privacy.nav":"隐私政策","privacy.sectionTitle":"数据处理说明（GDPR Art.13 逐项告知）","privacy.p1":"1. 控制者与联系方式：数据控制者为 Doviren（域名 hub.piccalc.com），由本站独立运营。数据保护、投诉、纠错与权利请求统一使用联系邮箱 akk@dds.lxi.be（本页提供 mailto 链接）。我们通常在 3–7 个工作日内回复，法定答复期限不超过一个月（GDPR Art.12(3)）。控制者法定姓名与邮政地址可经该邮箱书面索取。","privacy.p2":"2. 处理目的与法律依据：点击「开始检测」即表示你明确同意，我们仅为「向你本人回显网络归属信息」这一目的处理数据。两种入口（回显本次连接的公网 IP、以及按你主动输入的一个 IP 地址）都只把该 IP 字符串交给本地离线库，查出该 IP 段的公开归属；Cloudflare 边缘的国家 / 地区 / ASN 等元数据一律不参与归属判断。依据为 GDPR Art.6(1)(a) 同意；你可随时停止使用本工具，停止不影响此前处理的合法性。我们不把数据用于广告、画像、统计或任何二次目的。","privacy.p3":"3. 数据类别：本次请求的源 IP 地址（cf-connecting-ip）、你主动输入的一个 IP 字符串、离线库返回的国家 / 地区 / ASN / 运营商等公开归属字段。我们不读取、不使用 Cloudflare 边缘附带的地理元数据。输入查询只返回 IP 段的公开归属行，不返回、不推断、不关联使用该地址的自然人身份。我们不收集姓名、账号、设备指纹、Cookie 标识符、精确 GPS 位置，也不提供身份识别或人员定位服务。浏览器候选地址仅在你的浏览器内生成与展示，不构成服务端收集的数据。","privacy.p4":"4. 接收方与子处理者：Cloudflare, Inc.（美国，边缘网络与 Workers 执行环境，作为处理者）仅提供本次连接的 IP 字符串并承载本站；归属字段不来自边缘。DB-IP 与 GeoNames 仅作为离线静态数据集的著作权方，运行时不接收任何访客数据。IP 归属查询不向任何第三方发送所查 IP，不发广告或分析请求。浏览器地址暴露自查仅在点击「开始检测」后执行：浏览器会向标准 STUN 端点发起一次连接以取得公网反射地址，该连接由浏览器直接发出，本站不接收、不存储候选地址；候选地址只在你的浏览器内展示，不上传服务端。","privacy.p5":"5. 跨境传输：Cloudflare 为美国公司，边缘节点可能位于欧洲经济区之外。跨境传输依据 Cloudflare 现行数据处理附录（DPA）及其公布的标准合同条款（SCC）/ 欧盟-美国数据隐私框架（DPF）机制；所适用机制以 Cloudflare 当前 DPA 文本为准，副本可经联系邮箱索取。离线库作为本站静态数据提供（仅静态库文件），运行时只在本站内部读取，不产生向任何第三方的数据传输。","privacy.p6":"6. 保存期限：查询响应为 Cache-Control: no-store；Worker 不写日志，随站点部署的静态目录仅存放离线库文件、不写入任何访客个人数据。你输入过哪个 IP、查到什么结果，服务端一律不记录，服务端个人数据保存期限为 0。本站不在浏览器本地写入任何同意状态或检测记录；不上传、不留服务端副本。","privacy.p7":"7. 你的权利：你有权请求访问、更正、删除、限制处理、数据可携，有权撤回同意、反对处理，并向所在成员国监管机构投诉。由于服务端不留存副本，多数请求将以「无留存数据」答复；我们仍提供统一受理邮箱 akk@dds.lxi.be 与不超过一个月的答复时限，具体行使方式见 {{rights}} 页。","privacy.p8":"8. 精度与纠错：国家 / ASN / 运营商为库映射字段，地区仅在该 IP 段的库记录有值时出现；库没有的列不显示。在共享出口或多级转发的网络环境下，显示的是该网络的公开归属信息。若结果明显有误，可发邮件至 akk@dds.lxi.be，或通过 DB-IP 官网的结果纠错入口反馈数据源问题；我们不以免责声明替代纠错。","privacy.p9":"9. 自动化决策与儿童：本站不作画像、不作出具法律效力的自动化决策，不向儿童定向提供服务，也不刻意收集 16 岁以下用户数据。","privacy.p10":"10. 许可与署名：本站地理数据使用 DB-IP Lite（CC BY 4.0），其中部分地名数据来自 GeoNames（CC BY 4.0）。凡显示或使用其结果的页面均常驻「IP Geolocation by DB-IP」回链、CC BY 4.0 许可链接与 GeoNames 署名。数据仅作索引与格式整理，原始取值未改动。","privacy.p11":"11. 同意记录与举证：点击「开始检测」即表示你已明确同意本页按钮下方展示的处理范围；本站不生成同意回执、不写入本地存储，服务端也不保存任何同意记录。你随时可以关闭页面停止本次自查。","privacy.p12":"12. 生效与变更：本政策生效日 2026-11-14。如功能、处理目的或接收方发生变化，会先更新本页与 {{terms}} 页，并在检测按钮下方重新公示处理范围。","about.title":"关于本站","about.subtitle":"Doviren 是什么、数据从哪来、能提供什么，以及不提供什么","about.nav":"关于","about.sectionTitle":"关于 Doviren","about.p1":"Doviren（hub.piccalc.com）是一个面向中文与英文使用者的独立网络状态自查站，为独立运营的站点，统一联系邮箱 akk@dds.lxi.be。","about.p2":"当前可立即使用的是「IP 归属查询」与「浏览器地址暴露自查」：前者回显本次连接的公网 IP，以及由离线库查得的国家、ASN、运营商等公开归属字段（库中实际有值的字段才显示；库没有的列不摆框）；后者在点击「开始检测」后，列出本次收集实际产生的候选地址。","about.p3":"本机检测与输入 IP 查询统一只读随站部署的 DB-IP Lite（City-Lite + ASN-Lite）离线库。Cloudflare 边缘只提供本次连接的 IP 字符串，其 country / region / ASN 等元数据不参与归属判断（那是连接侧路由视图，与 IP 段注册归属可能不一致）。库月度更新，页面显示可审计版本与构建月。IP 归属查询全部在本站完成，该 IP 仅用于本次回显、不写入任何存储；浏览器地址暴露自查会由浏览器向标准 STUN 端点发起一次连接，详见 {{privacy}}。","about.p4":"本站不记录日志、不写入含个人数据的存储、不加载广告、不加载统计脚本、不使用 Cookie 标识符、不提供身份识别或人员定位功能；输入查询只返回 IP 段的公开归属数据，不识别使用该地址的人。所有检测都在你主动点击「开始检测」后才发起。","about.p5":"国家 / ASN / 运营商为库映射字段，地区仅在该 IP 段有记录时出现；库没有的列整块不显示，不填近似值。库未加载明写「版本未知」。月更库对新分配 IP 段最多滞后一个月。","about.p6":"许可与致谢：离线数据 © DB-IP（CC BY 4.0），部分地名数据 © GeoNames contributors（CC BY 4.0）。回链与完整署名常驻于每个结果页底栏。详见 {{terms}} 与 {{privacy}}。","terms.title":"使用条款","terms.subtitle":"允许用途、精度边界、许可署名与责任范围，使用前请先阅读","terms.nav":"条款","terms.sectionTitle":"使用条款（Terms of Use）","terms.p1":"1. 服务范围：本站按「现状」提供 IP 归属查询：回显本次连接的公网 IP 或你主动输入的一个 IPv4 / IPv6 地址，并统一由本地离线库查出该 IP 段的公开归属；Cloudflare 边缘元数据不参与判断。本站不构成人员定位、身份识别、法律取证或安全审计服务，也不保证库估计值精确到具体地址或个人。","terms.p2":"2. 允许用途：可用于核对本次连接的公网地址与归属信息、排查公共网络链路、一般的网络调试与学习。允许商业与商业站点使用，但不得把本站结果作为唯一依据作出对他人有法律或经济影响的决定。","terms.p3":"3. 禁止用途：不得用于识别具体家庭、住户或自然人，不得用于信贷、保险、雇佣、租房、政府许可等受 FCRA 或类似法规约束的资格审查，不得用于骚扰、追踪、定位他人。输入 IP 查询只返回 IP 段的公开归属数据、不识别使用该地址的人；超出速率限制的自动化批量请求同样禁止。","terms.p4":"4. 精度边界：国家 / ASN / 运营商是 IP 段的库映射字段，地区仅在该 IP 段的库记录有值时出现；库没有的列不显示、不生成近似值。月更库对新分配 IP 段最多滞后一个月；在共享出口或多级转发的网络环境下，观测对象是该网络的公网地址，而非你的设备本身。","terms.p5":"5. 第三方权利与署名：离线地理数据 © DB-IP，按 CC BY 4.0 授权；其中部分地名数据来自 GeoNames（CC BY 4.0）。按 DB-IP 官方许可条件，凡显示或使用其结果的页面必须包含指向 db-ip.com 的回链 —— 本站已在每个结果页与所有法务页底栏常驻该回链，并附 CC BY 4.0 许可链接与 GeoNames 署名。数据仅做排序与相邻同值段合并的格式转换，原始取值未改动，此修改已明示。","terms.p6":"6. 关于「竞争性 API」条款的说明：DB-IP 付费产品的服务条款含「不得用数据库提供与之竞争的商业 IP 地理定位 API」，但该条明文不适用于按 CC BY 4.0 授权的免费下载库。本站使用免费 Lite 库、以离线方式运行，结果只回显给发起本次查询的访客，不对外提供 IP 地理定位 API 或批量查询服务。","terms.p7":"7. 无担保：DB-IP 与本站均不提供任何明示或默示担保；数据按「现状」提供。若发现明显错误，请发邮件至 akk@dds.lxi.be 或通过 DB-IP 官网纠错入口反馈，我们会核实并更新索引。","terms.p8":"8. 隐私与同意：数据处理见 {{privacy}}；权利行使见 {{rights}}。点击「开始检测」即表示你已阅读并同意按钮下方公示的处理范围；在此之前本站不会发起任何检测请求。","terms.p9":"9. 变更与联系：条款生效日 2026-11-14。条款、功能或接收方发生变化时会先更新本页；问题统一发至 akk@dds.lxi.be，通常 3–7 个工作日内回复。","rights.title":"你的数据权利","rights.subtitle":"如何行使访问、删除、撤回、投诉与结果纠错等权利，以及我们如何答复","rights.nav":"数据权利","rights.sectionTitle":"数据主体权利与受理方式","rights.p1":"1. 你享有 GDPR 赋予的访问、更正、删除、限制处理、数据可携、撤回同意、反对处理，以及向所在成员国监管机构投诉的权利（GDPR Art.15–21、Art.77）。","rights.p2":"2. 统一受理入口：akk@dds.lxi.be（本页提供可直接使用的 mailto 链接）。我们通常在 3–7 个工作日内回复，法定答复期限不超过一个月（GDPR Art.12(3)）；复杂情形需延长的，会在一个月内告知理由。","rights.p3":"3. 零留存说明：服务端不写日志，随站点部署的静态目录仅保存离线库文件、不保存任何访客数据，查询响应为 no-store。因此「访问 / 删除 / 可携」类请求多数会答复「无留存的服务端个人数据副本」；我们不会以「没有数据」为由拒绝受理请求本身。","rights.p4":"4. 撤回同意：你随时可以关闭页面、停止使用本工具；本站不保存任何同意记录，也不在浏览器本地留存检测数据。停止使用不影响此前处理的合法性。","rights.p5":"5. 同意举证：本站不生成同意回执、不保存同意记录；点击「开始检测」即表示同意，处理范围以按钮下方公示文字与 {{privacy}} 页为准。","rights.p6":"6. 结果纠错：若国家 / 地区 / ASN 明显有误，请发邮件至 akk@dds.lxi.be，注明观测时间、IP 与期望值；涉数据源本身的可同时通过 DB-IP 官网结果页的纠错入口提交。我们只更正可核验的事实，不为了满足期望而改写观测值。","rights.p7":"7. 投诉：若认为处理不符合 GDPR，可向你常居地、工作地或涉嫌侵权发生地的成员国监管机构投诉；EEA 监管机构名录由欧洲数据保护委员会（EDPB）公布。也欢迎先通过上面的邮箱与我们沟通。","rights.p8":"8. 美国用户：CCPA/CPRA 下我们不出售、不共享个人信息，不作跨情境行为广告；本站不使用广告 Cookie 或统计标识，并尊重全局隐私控制（GPC）信号（因为我们不据此收集任何数据）。","legal.effective":"本页生效日 2026-11-14","legal.contactLabel":"统一联系邮箱","legal.back":"返回总览","legal.links":"相关页面：{{about}} · {{privacy}} · {{terms}} · {{rights}}","method.title":"方法与精度说明","attr.title":"数据与许可署名","attr.dbip":"IP Geolocation by DB-IP","attr.license":"CC BY 4.0","attr.geonames":"部分地名数据 © GeoNames contributors (CC BY 4.0)","attr.modified":"数据仅作索引与格式整理，原始取值未改动。","attr.libReady":"DB-IP Lite 版本","attr.libMissing":"离线库未加载 · 版本未知（不编造库值）","attr.licenseNote":"按 DB-IP 许可要求，本链接常驻于所有显示或使用其数据的页面。","lookup.title":"查询任意 IP","lookup.placeholder":"输入 IPv4 或 IPv6，例如 8.8.8.8 或 240e:37b::1","lookup.run":"查询该 IP","lookup.clear":"清空","lookup.hint":"填入地址后，点「开始检测」或「查询该 IP」都只查这个地址；留空点「开始检测」才查本机连接。查询只在本页完成，不会把输入发送给其它网站，也不记录你查过什么。","lookup.rtcSkipped":"本次仅查询输入地址，未做本机检测","lookup.invalid":"这不是有效的 IPv4 / IPv6 地址，未发起任何请求。","lookup.subjectManual":"查询对象：你输入的 IP（本页查询结果）","lookup.subjectSelf":"查询对象：本次连接的 IP（本页查询结果）","lookup.libMissingTitle":"离线库未加载","lookup.libMissing":"离线 DB-IP Lite 库尚未加载，暂时无法查询任意 IP；本机查询同样不编值。未加载期间页面如实写明，不返回任何猜测值。","lookup.noRowTitle":"该地址无公开归属数据","lookup.noRow":"当前库版本没有覆盖该地址的公开归属行。保留地址、私有地址与新分配的段常见这种情况，属真实结果，不是故障。","lookup.running":"正在查询…","lookup.busy":"上一次查询还在进行，请稍候再点一次。","lookup.diagOk":"✓ 查询完成","lookup.diagLib":"⚠ 离线库未加载，输入查询不可用","lookup.scopeNote":"结果描述 IP 段的归属，不代表使用该地址的人；库中没有的列不显示，估计值不作为定位依据。","ip.crossManual":"单一数据源（本地离线库）","ov.cardRtc":"列出浏览器本次收集实际产生的候选地址，并与本次连接出口逐项核对。","ov.cardLink":"打开自查","rtc.explainTitle":"浏览器地址暴露自查说明","rtc.explain1":"浏览器在建立点对点连接时会收集本机候选地址，用于协商通信路径。本页只列出本次收集实际产生的候选地址。","rtc.explain2":"现代浏览器通常会用临时名称代替内网地址；是否显示具体地址，取决于浏览器自身的策略与设置。内网地址本身不是这项自查的主要风险。","rtc.explain3":"自查依据 srflx 公网反射地址与 host 公网地址：先剔除 10/8、172.16/12、192.168/16、fc00::/7 与 .local 临时名称，再按 IPv4 / IPv6 分别与本次连接出口比对。本站不采集、不上传这些地址。","rtc.explain4":"本次会并发连接多个公共 STUN 端点以取得公网反射地址；结果仅描述这一次连接、这一条路径，不代表其他浏览器或网络下的表现。","rtc.compareTitle":"本次连接出口地址","rtc.match":"本次未检测到 WebRTC 泄露。","rtc.noPublic":"本次没拿到可比对的公网地址，无法判定是否泄露；这不等于没泄露。","rtc.scope":"结果仅描述这一次连接、这一个浏览器、这一条路径；relay（TURN 中继）只做展示，不参与判定。","ov.cardIp":"查看本次连接的公网 IP 及其公开归属信息。","rtc.col.compare":"与连接出口","rtc.col.category":"IP来源归类","rtc.swipeHint":"← 左右滑动查看完整表格 →","rtc.cat.hostPrivate":"host（内网本机）","rtc.cat.hostPublic":"host（本机公网）","rtc.cat.srflx":"srflx（STUN 公网反射）","rtc.cat.relay":"relay（TURN 中继）","rtc.cat.prflx":"prflx（对等反射，不参与判定）","rtc.cat.other":"其他（不参与判定）","rtc.cmp.notUsed":"不参与判定","rtc.cmp.noPeer":"未取得同版本出口","rtc.verdict.okTitle":"未检测到 WebRTC 泄露","rtc.verdict.okNote":"本次收到的公网候选地址与连接出口一致；仅限这一条路径与这一次检测。","rtc.verdict.okSup":"下方表格仍列出本次全部候选，便于你自己复核；换网络或换浏览器后结果可能不同。","rtc.verdict.leakTitle":"检测到 WebRTC 泄露","rtc.verdict.leakNote":"本次检测到 {n} 个与网页出口不同的公网地址：浏览器绕过当前出口，向页面暴露了另一个公网地址，这就是 WebRTC 泄露。表格内已标出这些地址（srflx 为 STUN 看到的公网反射地址，host 为本机公网地址）。","rtc.verdict.leakSup":"下方表格列出本次全部候选，便于复核；是否调整网络配置由你决定。","rtc.verdict.grayTitle":"本次无法判定是否泄露","rtc.verdict.grayNote":"本次没收到任何可比对的地址，既不能说泄露，也不能说没泄露，这不等于没泄露。常见于当前网络或浏览器把 UDP 探测整条接管；本页不猜测具体原因。可先在另一种网络状态测一次，再回到当前状态复测。","rtc.verdict.noPublicTitle":"本次无法判定是否泄露","rtc.verdict.noPublicNote":"本次只拿到内网地址、临时名称或中继地址，或缺少同版本的连接出口，没拿到可比对的公网地址。这不等于没泄露，也不能算已泄露。表格仍列出本次全部候选。","rtc.verdict.unsupportedTitle":"本浏览器未开放候选地址收集接口","rtc.verdict.unsupportedNote":"本次无法列举任何候选地址，因此无法判定是否泄露；这与是否发生泄露无关。","rtc.verdict.baselineHit":"与上次观测对照：本次复现了 {n} 个上次记录到的公网地址，可结合上方比对结果一起看。","rtc.verdict.baselineMiss":"与上次观测对照：本次未复现上次记录到的公网地址；若本次零候选，仍属无法判定。","rtc.verdict.disclaimer":"说明：本项自查只反映浏览器本次实际交出的候选地址，会受浏览器策略与当前网络配置影响；没有可比对的公网地址时一律写「无法判定是否泄露」，不承诺绝对精准。IPv4 与 IPv6 分别独立比对。","rtc.internalRiskNote":"本项检测会比对浏览器暴露的公网地址与网页出口：不一致就是发生了 WebRTC 泄露。建议先在网络直连状态测一次，再在当前网络状态复测，本页会自动与上次观测对照。","rtc.netLegendTitle":"地址分类统计","rtc.legendLine":"公网IP {pub} 条 · 内网局域网IP {priv} 条 · 其他 {other} 条","rtc.badgePublic":"公网IP","rtc.badgePrivate":"内网局域网IP","rtc.stateOk":"成功","rtc.stateBad":"异常","rtc.verdict.exitLine":"本次连接出口：IPv4 {v4} · IPv6 {v6}","rtc.cmp.same":"一致","rtc.cmp.diff":"不同","rtc.cmp.na":"不适用","rtc.cmp.pending":"未取得连接出口","rtc.alias":"浏览器临时名称","rtc.metaStun":"返回公网反射地址的 STUN 端点组：{a}/{t}","rtc.metaLine":"去重后 {n} 条候选 · 耗时 {ms} ms · {state}","rtc.metaComplete":"收集完成","rtc.metaTimeout":"到达时限，结果可能不完整","rtc.metaUnsupported":"浏览器不支持"};
;
var __name = function (f, n) { try { Object.defineProperty(f, 'name', { value: n, configurable: true }); } catch (e) {} return f; };
var __defProp = function (o, k, d) { try { return Object.defineProperty(o, k, d); } catch (e) { return o; } };
var __defNormalProp = function (o, k, v) { try { o[k] = v; } catch (e) {} return o; };
var __publicField = function (o, k, v) { try { o[k] = v; } catch (e) {} return o; };
var __accessCheck = function () {};
var __copyProps = function (a, b) { try { return Object.assign(a, b); } catch (e) { return a; } };
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __spreadValues = function (a, b) { try { return Object.assign({}, a, b); } catch (e) { return a; } };
var __spreadArray = function (a, b) { try { return a.concat(b); } catch (e) { return a; } };
window.IPCK_PAGE = {"lang":"zh-CN","structure":"overview","mode":"overview","version":"v50-r3","policyVersion":"2026-11-14.2","contact":"akk@dds.lxi.be","publicMode":true,"features":{"ip":true,"arbitraryIp":true,"webrtc":true},"lib":{"provider":"DB-IP Lite (City-Lite + ASN-Lite)","license":"CC BY 4.0","attribution":"IP Geolocation by DB-IP","attributionUrl":"https://db-ip.com/","version":null,"buildMonth":null,"fetchedAt":null,"sourceUrl":null,"checksum":null,"rowCount":0,"ipv6RowCount":0,"shardCount":null,"ipv6ShardCount":null,"ipv6":false,"status":"not-loaded","from":"inline","mode":"inline"}};
;
var __name = function (f, n) { try { Object.defineProperty(f, 'name', { value: n, configurable: true }); } catch (e) {} return f; };
var __defProp = function (o, k, d) { try { return Object.defineProperty(o, k, d); } catch (e) { return o; } };
var __defNormalProp = function (o, k, v) { try { o[k] = v; } catch (e) {} return o; };
var __publicField = function (o, k, v) { try { o[k] = v; } catch (e) {} return o; };
var __accessCheck = function () {};
var __copyProps = function (a, b) { try { return Object.assign(a, b); } catch (e) { return a; } };
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __spreadValues = function (a, b) { try { return Object.assign({}, a, b); } catch (e) { return a; } };
var __spreadArray = function (a, b) { try { return a.concat(b); } catch (e) { return a; } };
window.IPCK_GEO_ZH = {"note":"","map":{"country":{"CN":"中国","HK":"中国香港","TW":"中国台湾","MO":"中国澳门","US":"美国","GB":"英国","UK":"英国","JP":"日本","KR":"韩国","SG":"新加坡","MY":"马来西亚","TH":"泰国","VN":"越南","PH":"菲律宾","ID":"印度尼西亚","IN":"印度","AU":"澳大利亚","NZ":"新西兰","CA":"加拿大","DE":"德国","FR":"法国","IT":"意大利","ES":"西班牙","PT":"葡萄牙","NL":"荷兰","BE":"比利时","CH":"瑞士","AT":"奥地利","SE":"瑞典","NO":"挪威","DK":"丹麦","FI":"芬兰","PL":"波兰","CZ":"捷克","GR":"希腊","TR":"土耳其","RU":"俄罗斯","UA":"乌克兰","BR":"巴西","MX":"墨西哥","AR":"阿根廷","CL":"智利","CO":"哥伦比亚","ZA":"南非","EG":"埃及","AE":"阿联酋","SA":"沙特阿拉伯","IL":"以色列","NG":"尼日利亚","KE":"肯尼亚","IE":"爱尔兰","LU":"卢森堡","RO":"罗马尼亚","HU":"匈牙利","SK":"斯洛伐克","SI":"斯洛文尼亚","HR":"克罗地亚","BG":"保加利亚","RS":"塞尔维亚","IS":"冰岛","EE":"爱沙尼亚","LV":"拉脱维亚","LT":"立陶宛","GE":"格鲁吉亚","KZ":"哈萨克斯坦","PK":"巴基斯坦","BD":"孟加拉国","LK":"斯里兰卡","NP":"尼泊尔","MM":"缅甸","KH":"柬埔寨","LA":"老挝","MN":"蒙古","BN":"文莱","CY":"塞浦路斯","MT":"马耳他","ZZ":"未知"},"region":{"Guangdong":"广东","Beijing":"北京","Shanghai":"上海","Tianjin":"天津","Chongqing":"重庆","Hebei":"河北","Shanxi":"山西","Liaoning":"辽宁","Jilin":"吉林","Heilongjiang":"黑龙江","Jiangsu":"江苏","Zhejiang":"浙江","Anhui":"安徽","Fujian":"福建","Jiangxi":"江西","Shandong":"山东","Henan":"河南","Hubei":"湖北","Hunan":"湖南","Hainan":"海南","Sichuan":"四川","Guizhou":"贵州","Yunnan":"云南","Shaanxi":"陕西","Gansu":"甘肃","Qinghai":"青海","Inner Mongolia":"内蒙古","Inner Mongol":"内蒙古","Guangxi":"广西","Tibet":"西藏","Xizang":"西藏","Ningxia":"宁夏","Xinjiang":"新疆","Hong Kong":"香港","Macau":"澳门","Macao":"澳门","Taiwan":"台湾","California":"加利福尼亚州","New York":"纽约州","Texas":"得克萨斯州","Washington":"华盛顿州","Ontario":"安大略","England":"英格兰","Tokyo":"东京都","Osaka":"大阪府","Bavaria":"巴伐利亚"},"city":{"Guangzhou":"广州","Shenzhen":"深圳","Beijing":"北京","Shanghai":"上海","Hangzhou":"杭州","Nanjing":"南京","Chengdu":"成都","Wuhan":"武汉","Xi'an":"西安","Tianjin":"天津","Chongqing":"重庆","Dongguan":"东莞","Foshan":"佛山","Suzhou":"苏州","Zhengzhou":"郑州","Changsha":"长沙","Qingdao":"青岛","Shenyang":"沈阳","Dalian":"大连","Jinan":"济南","Hefei":"合肥","Fuzhou":"福州","Xiamen":"厦门","Kunming":"昆明","Nanchang":"南昌","Nanning":"南宁","Haikou":"海口","Hong Kong":"香港","Macau":"澳门","Taipei":"台北","San Jose":"圣何塞","Los Angeles":"洛杉矶","New York":"纽约","San Francisco":"旧金山","Seattle":"西雅图","London":"伦敦","Tokyo":"东京","Osaka":"大阪","Seoul":"首尔","Singapore":"新加坡","Sydney":"悉尼","Toronto":"多伦多","Paris":"巴黎","Berlin":"柏林","Frankfurt":"法兰克福","Amsterdam":"阿姆斯特丹"},"tz":{"Asia/Shanghai":"亚洲/上海","Asia/Hong_Kong":"亚洲/香港","Asia/Taipei":"亚洲/台北","Asia/Tokyo":"亚洲/东京","Asia/Seoul":"亚洲/首尔","Asia/Singapore":"亚洲/新加坡","Asia/Dubai":"亚洲/迪拜","Asia/Kolkata":"亚洲/加尔各答","America/Los_Angeles":"美洲/洛杉矶","America/New_York":"美洲/纽约","America/Chicago":"美洲/芝加哥","Europe/London":"欧洲/伦敦","Europe/Paris":"欧洲/巴黎","Europe/Berlin":"欧洲/柏林","UTC":"协调世界时"}},"orgKeys":[["chinatelecom","中国电信"],["china telecom","中国电信"],["chinanet","中国公用互联网"],["china unicom","中国联通"],["china mobile","中国移动"],["cernet","中国教育和科研计算机网"],["tencent","腾讯"],["alibaba","阿里云"],["baidu","百度"],["cloudflare","Cloudflare"],["google","Google"],["amazon","亚马逊"],["microsoft","微软"],["apple","苹果"],["akamai","Akamai"],["softbank","软银"],["ntt","NTT"],["kddi","KDDI"],["deutsche telekom","德国电信"],["vodafone","沃达丰"],["orange","Orange"],["telefonica","西班牙电信"],["verizon","Verizon"],["at&t","AT&T"],["comcast","Comcast"],["telecom italia","意大利电信"],["korea telecom","韩国电信"],["sk broadband","SK宽带"],["singtel","新加坡电信"],["telstra","澳洲电信"]]};
;
var __name = function (f, n) { try { Object.defineProperty(f, 'name', { value: n, configurable: true }); } catch (e) {} return f; };
var __defProp = function (o, k, d) { try { return Object.defineProperty(o, k, d); } catch (e) { return o; } };
var __defNormalProp = function (o, k, v) { try { o[k] = v; } catch (e) {} return o; };
var __publicField = function (o, k, v) { try { o[k] = v; } catch (e) {} return o; };
var __accessCheck = function () {};
var __copyProps = function (a, b) { try { return Object.assign(a, b); } catch (e) { return a; } };
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __spreadValues = function (a, b) { try { return Object.assign({}, a, b); } catch (e) { return a; } };
var __spreadArray = function (a, b) { try { return a.concat(b); } catch (e) { return a; } };
const STUN_GROUPS = [{"id":"g1","urls":["stun:stun.l.google.com:19302"]},{"id":"g2","urls":["stun:stun1.l.google.com:19302"]},{"id":"g3","urls":["stun:stun.cloudflare.com:3478","stun:stun.cloudflare.com:53"]},{"id":"g4","urls":["stun:global.stun.twilio.com:3478"]}];
const STUN_URLS = ["stun:stun.l.google.com:19302","stun:stun1.l.google.com:19302","stun:stun.cloudflare.com:3478","stun:stun.cloudflare.com:53","stun:global.stun.twilio.com:3478"];
const STUN_SOURCE = "multiple public STUN endpoints, concurrent groups (observed candidates only)";
const COLLECT_TIMEOUT_MS = 8000;
const CANDIDATE_TYPES = ["host","srflx","prflx","relay"];
function isIpLiteral(s) {
  var v = String(s || '').split('%')[0];
  if (/^\d{1,3}(\.\d{1,3}){3}$/.test(v)) {
    return v.split('.').every(function (p) { return Number(p) <= 255; });
  }
  if (v.indexOf(':') >= 0 && /^[0-9a-fA-F:.]+$/.test(v)) return true;
  return false;
}
function parseCandidate(line) {
  if (!line || typeof line !== 'string') return null;
  var raw = line.trim();
  if (!raw) return null;
  var parts = raw.split(/\s+/);
  if (parts.length < 8) return null;
  // "candidate:<foundation> <component> <transport> <priority> <address> <port> typ <type> ..."
  var foundation = String(parts[0] || '').replace(/^candidate:/i, '');
  var component = parts[1];
  var transport = parts[2];
  var priority = parts[3];
  var address = parts[4];
  var port = parts[5];
  var typIdx = parts.indexOf('typ');
  var type = typIdx >= 0 ? parts[typIdx + 1] : null;
  if (!foundation || !/^[0-9a-zA-Z+/=]+$/.test(foundation)) return null;
  if (!/^\d+$/.test(component || '')) return null;
  if (['udp', 'tcp'].indexOf(String(transport || '').toLowerCase()) < 0) return null;
  if (!/^\d+$/.test(priority || '')) return null;
  if (!/^\d+$/.test(port || '')) return null;
  if (!address || !type) return null;
  if (CANDIDATE_TYPES.indexOf(type) < 0) return null;
  var obfuscated = /\.local\.?$/i.test(address);
  if (!obfuscated && !isIpLiteral(address)) return null;
  var ri = parts.indexOf('raddr');
  var raddr = ri >= 0 ? (parts[ri + 1] || null) : null;
  var rp = parts.indexOf('rport');
  var rport = rp >= 0 ? (parts[rp + 1] || null) : null;
  var network = (type === 'srflx' || type === 'prflx') ? 'public'
    : (type === 'relay' ? 'relay' : (obfuscated ? 'hidden' : 'private'));
  return {
    type: type,
    address: address,
    port: port,
    transport: transport,
    foundation: foundation,
    component: component,
    priority: priority,
    relatedAddress: raddr,
    relatedPort: rport,
    obfuscated: obfuscated,
    exposed: !obfuscated,
    network: network,
    raw: raw,
  };
}
async function collectOne(group, timeoutMs) {
  var base = { id: group.id, urls: group.urls, supported: false, candidates: [],
    complete: false, timedOut: false, srflxCount: 0, reason: '' };
  if (typeof RTCPeerConnection === 'undefined') {
    base.reason = 'RTCPeerConnection unavailable';
    return base;
  }
  var pc;
  try { pc = new RTCPeerConnection({ iceServers: [{ urls: group.urls }] }); }
  catch (e) { base.reason = 'RTCPeerConnection init failed'; return base; }
  base.supported = true;

  var found = [];
  var seen = Object.create(null);
  var settle;
  var done = new Promise(function (resolve) { settle = resolve; });
  var finished = false, complete = false, timedOut = false;
  function finish(why) {
    if (finished) return;
    finished = true;
    if (why === 'complete') complete = true;
    if (why === 'timeout') timedOut = true;
    settle();
  }
  function push(line) {
    var p = parseCandidate(line);
    if (!p) return;
    var key = p.type + '|' + p.address + '|' + (p.relatedAddress || '');
    if (seen[key]) return;
    seen[key] = true;
    found.push(p);
  }
  pc.onicecandidate = function (ev) {
    if (ev.candidate && ev.candidate.candidate) push(ev.candidate.candidate);
    else if (ev.candidate === null) finish('complete');
  };
  try {
    pc.onicegatheringstatechange = function () {
      if (pc.iceGatheringState === 'complete') finish('complete');
    };
  } catch (e) {}
  try { pc.createDataChannel('Doviren'); } catch (e) {}
  try {
    var offer = await pc.createOffer();
    await pc.setLocalDescription(offer);
  } catch (e) { finish('error'); }
  var hardTimer = setTimeout(function () { finish('timeout'); }, timeoutMs);
  await done;
  clearTimeout(hardTimer);
  try { pc.close(); } catch (e) {}

  base.candidates = found;
  base.complete = complete;
  base.timedOut = timedOut;
  base.srflxCount = found.filter(function (c) { return c.type === 'srflx'; }).length;
  if (!found.length) base.reason = complete ? 'gathering complete, no candidates' : 'no STUN response';
  return base;
}
async function collectCandidates(options) {
  const opts = options || {};
  const groups = opts.stunGroups || STUN_GROUPS;
  const timeoutMs = opts.timeoutMs || COLLECT_TIMEOUT_MS;
  const startedAt = Date.now();

  const results = await Promise.all(groups.map(function (g) {
    return collectOne(g, timeoutMs).catch(function (e) {
      return { id: g.id, urls: g.urls, supported: false, candidates: [],
        complete: false, timedOut: false, srflxCount: 0, reason: String((e && e.message) || e) };
    });
  }));

  const found = [];
  const seen = Object.create(null);
  results.forEach(function (r) {
    (r.candidates || []).forEach(function (p) {
      const key = p.type + '|' + p.address + '|' + (p.relatedAddress || '');
      if (seen[key]) return;
      seen[key] = true;
      found.push(p);
    });
  });

  const anySupported = results.some(function (r) { return r.supported; });
  return {
    supported: anySupported,
    candidates: found,
    uniqueCount: found.length,
    gatheringComplete: results.every(function (r) { return r.complete; }),
    timedOut: results.some(function (r) { return r.timedOut; }),
    reason: anySupported ? '' : 'RTCPeerConnection unavailable',
    source: STUN_SOURCE,
    stunUrls: STUN_URLS,
    stunGroups: groups,
    groups: results.map(function (r) {
      return { id: r.id, urls: r.urls, supported: r.supported, srflxCount: r.srflxCount || 0,
        candidateCount: (r.candidates || []).length, complete: r.complete,
        timedOut: r.timedOut, reason: r.reason || '' };
    }),
    answeredGroups: results.filter(function (r) { return (r.srflxCount || 0) > 0; }).length,
    totalGroups: results.length,
    waitedMs: Date.now() - startedAt,
    observedAt: new Date().toISOString(),
  };
}
window.IPCK_RTC = { parseCandidate, collectCandidates, isIpLiteral, STUN_GROUPS, STUN_URLS, STUN_SOURCE, COLLECT_TIMEOUT_MS };
;
var __name = function (f, n) { try { Object.defineProperty(f, 'name', { value: n, configurable: true }); } catch (e) {} return f; };
var __defProp = function (o, k, d) { try { return Object.defineProperty(o, k, d); } catch (e) { return o; } };
var __defNormalProp = function (o, k, v) { try { o[k] = v; } catch (e) {} return o; };
var __publicField = function (o, k, v) { try { o[k] = v; } catch (e) {} return o; };
var __accessCheck = function () {};
var __copyProps = function (a, b) { try { return Object.assign(a, b); } catch (e) { return a; } };
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __spreadValues = function (a, b) { try { return Object.assign({}, a, b); } catch (e) { return a; } };
var __spreadArray = function (a, b) { try { return a.concat(b); } catch (e) { return a; } };
function escHtml(v) {
  return String(v == null ? '' : v)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}
function flagImgHtml(code) {
  var s = String(code == null ? '' : code).trim().toUpperCase();
  if (!/^[A-Z]{2}$/.test(s) || s === 'ZZ') return '';
  return '<img class="flagimg" alt="' + s + '" title="' + s +
    '" src="/flags/' + s.toLowerCase() + '.svg"> ';
}
function ipVersionOf(addr) {
  var s = String(addr || '').split('%')[0].trim();
  if (/^\d{1,3}(\.\d{1,3}){3}$/.test(s)) return 4;
  if (s.indexOf(':') >= 0 && /^[0-9a-fA-F:.]+$/.test(s)) return 6;
  return null;
}
function normIp(addr) {
  var s = String(addr || '').split('%')[0].trim().toLowerCase();
  var v = ipVersionOf(s);
  if (v === 4) return s.split('.').map(function (p) { return String(Number(p)); }).join('.');
  if (v !== 6) return s;
  var t = s, head = [], tail = [], parts;
  if (t.indexOf('::') >= 0) {
    var sp = t.split('::');
    head = sp[0] ? sp[0].split(':') : [];
    tail = sp[1] ? sp[1].split(':') : [];
    var miss = 8 - head.length - tail.length;
    var mid = [];
    for (var i = 0; i < miss; i++) mid.push('0');
    parts = head.concat(mid, tail);
  } else parts = t.split(':');
  return parts.map(function (h) { return ('0000' + (h || '0')).slice(-4); }).join(':');
}
function isPrivateHost(addr, obfuscated) {
  var s = String(addr || '').split('%')[0].trim().toLowerCase();
  if (!s) return true;
  if (/\.local\.?$/.test(s)) return true;
  if (obfuscated) return true;
  var v = ipVersionOf(s);
  if (v === 4) {
    var p = s.split('.').map(Number);
    if (p.length !== 4 || p.some(isNaN)) return true;
    if (p[0] === 10) return true;
    if (p[0] === 172 && p[1] >= 16 && p[1] <= 31) return true;
    if (p[0] === 192 && p[1] === 168) return true;
    if (p[0] === 127 || p[0] === 0) return true;
    if (p[0] === 169 && p[1] === 254) return true;
    return false;
  }
  if (v === 6) {
    var h = s.split(':')[0].replace(/^0+/, '') || '0';
    var n = parseInt(h, 16);
    if (isNaN(n)) return true;
    if ((n & 0xfe00) === 0xfc00) return true;
    if ((n & 0xffc0) === 0xfe80) return true;
    if (s === '::' || s === '::1') return true;
    return false;
  }
  return true;
}
function classifyCandidate(c) {
  if (!c) return 'other';
  if (c.type === 'srflx') return 'srflx';
  if (c.type === 'prflx') return 'prflx';
  if (c.type === 'relay') return 'relay';
  if (c.type === 'host') return isPrivateHost(c.address, c.obfuscated) ? 'hostPrivate' : 'hostPublic';
  return 'other';
}
function judgeLeak(list, conn) {
  var rows = list || [];
  var c4 = conn && conn.ipv4 ? normIp(conn.ipv4) : null;
  var c6 = conn && conn.ipv6 ? normIp(conn.ipv6) : null;
  var eligible = [], diffs = [], same = [], skipped = [];
  var hostPublicCount = 0, srflxPublicCount = 0;
  for (var i = 0; i < rows.length; i++) {
    var c = rows[i];
    if (!c) continue;
    var isHost = c.type === 'host';
    var isSrflx = c.type === 'srflx';
    if (!isHost && !isSrflx) continue;              // relay / prflx / other 仅展示
    if (c.obfuscated || isPrivateHost(c.address, c.obfuscated)) continue;  // 内网与临时名称剔除
    var v = ipVersionOf(c.address);
    if (v === null) { skipped.push(c); continue; }
    eligible.push(c);
    if (isHost) hostPublicCount++; else srflxPublicCount++;
    var exit = v === 4 ? c4 : c6;                    // 同版本出口，绝不跨 v4/v6
    if (!exit) { skipped.push(c); continue; }
    if (normIp(c.address) !== exit) diffs.push(c); else same.push(c);
  }
  var state;
  if (diffs.length) state = 'leak';                 // ① 任一同版本公网地址不一致
  else if (!eligible.length || !same.length) state = 'gray';  // ③ 无有效地址 / 无同版本出口
  else state = 'ok';                               // ② 全部一致
  return {
    state: state,
    hostPublicCount: hostPublicCount, srflxPublicCount: srflxPublicCount,
    eligibleCount: eligible.length,
    diffs: diffs, same: same, skipped: skipped, connV4: c4, connV6: c6
  };
}
function verdictCardHtml(state, L, j, detail) {
  var d = detail || {};
  var kind = d.kind || 'judged';
  var cls = state === 'leak' ? 'leak' : (state === 'gray' ? 'gray' : 'ok');
  var out = '<div class="ipck-verdict ' + cls + '">';
  if (kind === 'unsupported') {
    out += '<h3>' + escHtml(L('rtc.verdict.unsupportedTitle')) + '</h3>';
    out += '<p class="ipck-verdict-note">' + escHtml(L('rtc.verdict.unsupportedNote')) + '</p>';
  } else if (kind === 'noCandidates') {
    out += '<h3>' + escHtml(L('rtc.verdict.grayTitle')) + '</h3>';
    out += '<p class="ipck-verdict-note">' + escHtml(L('rtc.verdict.grayNote')) + '</p>';
  } else if (kind === 'noPublic') {
    out += '<h3>' + escHtml(L('rtc.verdict.noPublicTitle')) + '</h3>';
    out += '<p class="ipck-verdict-note">' + escHtml(L('rtc.verdict.noPublicNote')) + '</p>';
  } else if (state === 'leak') {
    out += '<h3>' + escHtml(L('rtc.verdict.leakTitle')) + '</h3>';
    out += '<p class="ipck-verdict-note">' + escHtml(String(L('rtc.verdict.leakNote')).split('{n}').join(String((j && j.diffs && j.diffs.length) || 0))) + '</p>';
    out += '<p class="ipck-verdict-sup">' + escHtml(L('rtc.verdict.leakSup')) + '</p>';
  } else if (state === 'gray') {
    out += '<h3>' + escHtml(L('rtc.verdict.grayTitle')) + '</h3>';
    out += '<p class="ipck-verdict-note">' + escHtml(L('rtc.verdict.grayNote')) + '</p>';
  } else {
    out += '<h3>' + escHtml(L('rtc.verdict.okTitle')) + '</h3>';
    out += '<p class="ipck-verdict-note">' + escHtml(L('rtc.verdict.okNote')) + '</p>';
    out += '<p class="ipck-verdict-sup">' + escHtml(L('rtc.verdict.okSup')) + '</p>';
  }
  if (j) {
    var line = L('rtc.verdict.exitLine').split('{v4}').join(j.connV4 || L('rtc.cmp.na'))
      .split('{v6}').join(j.connV6 || L('rtc.cmp.na'));
    out += '<p class="ipck-verdict-exit">' + escHtml(line) + '</p>';
  }
  if (d.baseline) {
    var hits = d.baselineHits || [];
    out += '<p class="ipck-verdict-sup">' + escHtml(hits.length
      ? String(L('rtc.verdict.baselineHit')).split('{n}').join(String(hits.length))
      : L('rtc.verdict.baselineMiss')) + '</p>';
  }
  return out + '</div>';
}
function renderResultBlocks(data, labels, mode) {
  var L = function (k) { return labels && Object.prototype.hasOwnProperty.call(labels, k) ? labels[k] : k; };
  var d = data || {};
  var started = !!d.started;
  var m = mode || 'overview';
  // 译名映射：Worker 端（globalThis.IPCK_PAGE 不存在）自动退化为不翻译。
  var G = (typeof globalThis !== 'undefined' && globalThis.IPCK_PAGE &&
           globalThis.IPCK_PAGE.lang === 'zh-CN' && globalThis.IPCK_GEO_ZH) ? globalThis.IPCK_GEO_ZH : null;
  function loc(kind, v) {
    if (!G || v == null || v === '') return v;
    var raw = String(v);
    var mp = (G.map && G.map[kind]) || {};
    if (mp[raw]) return mp[raw] + ' (' + raw + ')';
    if (kind === 'isp' && G.orgKeys) {
      for (var z = 0; z < G.orgKeys.length; z++) {
        if (raw.toLowerCase().indexOf(String(G.orgKeys[z][0]).toLowerCase()) >= 0)
          return G.orgKeys[z][1] + ' (' + raw + ')';
      }
    }
    return raw;
  }

  // ---- IP ----
  var ipHtml;
  if (!started) {
    ipHtml = '<div class="ipck-empty">' + escHtml(L('ov.empty')) + '</div>';
  } else if (d.ipError) {
    ipHtml = '<div class="ipck-notice"><b>' + escHtml(L('ip.apiUnreachableTitle')) + '</b><p>' + escHtml(L('ip.apiUnreachableBody')) + '</p></div>';
  } else if (!d.ip) {
    ipHtml = '<div class="ipck-empty">' + escHtml(L('state.notExposed')) + '</div>';
  } else if (d.ip.ip == null && d.ip.edgeOk === false) {
    // h3：边缘没注入头 ≠ 浏览器没暴露。明确区分部署层与观测层，不再误导。
    ipHtml = '<div class="ipck-notice"><b>' + escHtml(L('ip.edgeMissingTitle')) + '</b><p>' + escHtml(L('ip.edgeMissingBody')) + '</p></div>';
  } else {
    var f = d.ip.fields || {};
    // h21 · 库实际有值才渲染；本库无 city / timezone 列，故不摆这两格。
    var rows = [
      ['ov.country', loc('country', f.country), f.country], ['ov.region', loc('region', f.region)],
      ['ov.asn', f.asn], ['ov.isp', loc('isp', f.isp)],
      ['ov.networkType', f.networkType ? L('ov.networkType.' + f.networkType) : null],
      ['ov.networkRisk', f.networkRisk ? L('ov.networkRisk.' + f.networkRisk) : null],
    ];
    var big = m === 'ip'
      ? '<div class="ipck-big">' + escHtml(d.ip.ip || L('state.notExposed')) + '</div>'
      : '<div class="ipck-summary-ip"><span>' + escHtml(L('ov.ip')) + '</span><b>' + escHtml(d.ip.ip || L('state.notExposed')) + '</b></div>';
    var grid = '<div class="ipck-grid-fields">';
    for (var i = 0; i < rows.length; i++) {
      var val = rows[i][1];
      if (val == null || val === '') continue;
      var valHtml = escHtml(val);
      if (rows[i][0] === 'ov.country') valHtml = flagImgHtml(rows[i][2]) + valHtml;
      grid += '<div class="ipck-field"><span>' + escHtml(L(rows[i][0])) + '</span><b>' + valHtml + '</b></div>';
    }
    grid += '</div>';
    // [v32 本轮变更] 结果区只留用户真正需要的数据 + 许可回链。
    // 旧横幅、库加载状态、精度说明与译名注明一律不外显。
    var attrHtml = '';
    if (d.ip.attribution && d.ip.attribution.url) {
      attrHtml = '<div class="ipck-attr"><a href="' + escHtml(d.ip.attribution.url) + '" rel="noopener noreferrer nofollow" target="_blank">' + escHtml(d.ip.attribution.label) + '</a> · ' + escHtml(d.ip.attribution.license) + '</div>';
    }
    ipHtml = big + grid + attrHtml;
  }

  // ---- WebRTC（v48 · 证据陈列口径）----
  // 只陈述本次实际收到的候选：srflx / host 公网地址与本次连接出口不一致 = 检测到泄露。
  // 零候选、只有内网或临时名称、缺同版本出口，一律「无法判定」，绝不写「没泄露 / 安全」。
  var rtcHtml;
  var baseline = d.baseline || null;
  if (!started) {
    rtcHtml = '<div class="ipck-empty">' + escHtml(L('ov.empty')) + '</div>';
  } else if (!d.rtc || !d.rtc.supported) {
    rtcHtml = verdictCardHtml('gray', L, null, { kind: 'unsupported', baseline: baseline, baselineHits: [] });
  } else {
    var list = d.rtc.candidates || [];
    var conn = { ipv4: d.rtc.connectionIpv4 || null, ipv6: d.rtc.connectionIpv6 || null };
    if (!conn.ipv4 && !conn.ipv6) {
      var legacy = d.rtc.connectionIp || (d.ip && d.ip.ip) || null;
      if (legacy) {
        if (ipVersionOf(legacy) === 4) conn.ipv4 = legacy;
        else if (ipVersionOf(legacy) === 6) conn.ipv6 = legacy;
      }
    }
    // 公网候选 = srflx 反射地址或 host 公网地址，剔除 .local 临时名称与私网。
    var publicRows = list.filter(function (c) {
      return c && !c.obfuscated && (c.type === 'srflx' || c.type === 'host') &&
        ipVersionOf(c.address) !== null && !isPrivateHost(c.address, false);
    });
    var srflxCount = publicRows.filter(function (c) { return c.type === 'srflx'; }).length;
    var baselineHits = [];
    if (baseline && Array.isArray(baseline.addresses)) {
      publicRows.forEach(function (c) {
        var a = String(c.address).split('%')[0].trim().toLowerCase();
        if (baseline.addresses.indexOf(a) >= 0) baselineHits.push(c.address);
      });
    }
    var baseDetail = { baseline: baseline, baselineHits: baselineHits };

    // 候选全量陈列：不管能不能下结论，拿到什么就列什么。
    function tableHtml() {
      var pub = 0, priv = 0, otherN = 0;
      for (var z = 0; z < list.length; z++) {
        var kz = classifyCandidate(list[z]);
        if (kz === 'hostPublic' || kz === 'srflx' || kz === 'prflx' || kz === 'relay') pub += 1;
        else if (kz === 'hostPrivate' || list[z].obfuscated) priv += 1;
        else otherN += 1;
      }
      var s = '<div class="ipck-net-legend"><b>' + escHtml(L('rtc.netLegendTitle')) + '</b>' +
        '<span class="ipck-badge pub">' + escHtml(L('rtc.badgePublic')) + '</span>' +
        '<span class="ipck-badge priv">' + escHtml(L('rtc.badgePrivate')) + '</span>' +
        '<span class="ipck-legend-line">' + escHtml(String(L('rtc.legendLine'))
          .split('{pub}').join(String(pub)).split('{priv}').join(String(priv))
          .split('{other}').join(String(otherN))) + '</span></div>';
      s += '<div class="ipck-table-wrap"><table class="ipck-table"><thead><tr>' +
        '<th>' + escHtml(L('rtc.col.type')) + '</th>' +
        '<th>' + escHtml(L('rtc.col.address')) + '</th>' +
        '<th>' + escHtml(L('rtc.col.network')) + '</th>' +
        '<th>' + escHtml(L('rtc.col.status')) + '</th>' +
        '<th>' + escHtml(L('rtc.col.compare')) + '</th>' +
        '<th>' + escHtml(L('rtc.col.category')) + '</th>' +
        '</tr></thead><tbody>';
      for (var k = 0; k < list.length; k++) {
        var c = list[k];
        var rowKind = classifyCandidate(c);
        var addr = c.obfuscated
          ? escHtml(c.address) + ' (' + escHtml(L('rtc.alias')) + ')'
          : escHtml(c.address);
        var net = rowKind === 'hostPrivate' ? L('rtc.private')
          : (rowKind === 'hostPublic' ? L('rtc.publicHost')
            : (rowKind === 'srflx' || rowKind === 'prflx' ? L('rtc.public')
              : L('rtc.notExposed')));
        var st = c.obfuscated ? L('rtc.notExposed') : L('state.observed');
        var dot = c.obfuscated ? 'n' : 'g';
        var cmp;
        if (rowKind === 'hostPublic' || rowKind === 'srflx') {
          var vv = ipVersionOf(c.address);
          var ex = vv === 4 ? conn.ipv4 : (vv === 6 ? conn.ipv6 : null);
          cmp = !ex ? L('rtc.cmp.noPeer')
            : (normIp(c.address) === normIp(ex) ? L('rtc.cmp.same') : L('rtc.cmp.diff'));
        } else {
          cmp = L('rtc.cmp.notUsed');
        }
        var netCls = rowKind === 'hostPrivate' ? 'priv'
          : ((rowKind === 'hostPublic' || rowKind === 'srflx' || rowKind === 'prflx' || rowKind === 'relay') ? 'pub' : 'other');
        var netBadge = '<span class="ipck-badge ' + netCls + '">' + escHtml(net) + '</span>';
        s += '<tr><td>' + escHtml(c.type) + '</td><td>' + addr + '</td><td>' + netBadge +
          '</td><td><span class="ipck-dot ' + dot + '"></span>' + escHtml(st) + '</td><td>' +
          escHtml(cmp) + '</td><td>' + escHtml(L('rtc.cat.' + rowKind)) + '</td></tr>';
      }
      s += '</tbody></table></div>';
      s += '<p class="ipck-swipe-hint">' + escHtml(L('rtc.swipeHint')) + '</p>';
      var stateTxt = d.rtc.timedOut ? L('rtc.metaTimeout') : L('rtc.metaComplete');
      var meta = String(L('rtc.metaLine')).split('{n}').join(String(list.length))
        .split('{ms}').join(String(d.rtc.waitedMs == null ? 0 : d.rtc.waitedMs))
        .split('{state}').join(stateTxt);
      s += '<p class="ipck-precision">' + escHtml(meta) + '</p>';
      var groups = d.rtc.groups || [];
      var answered = typeof d.rtc.answeredGroups === 'number' ? d.rtc.answeredGroups
        : groups.filter(function (g) { return (g.srflxCount || 0) > 0; }).length;
      var total = typeof d.rtc.totalGroups === 'number' ? d.rtc.totalGroups : (groups.length || 1);
      s += '<p class="ipck-precision">' + escHtml(String(L('rtc.metaStun'))
        .split('{a}').join(String(answered)).split('{t}').join(String(total))) + '</p>';
      s += '<p class="ipck-precision">' + escHtml(L('rtc.precisionBody')) + '</p>';
      s += '<p class="ipck-scope">' + escHtml(L('rtc.scope')) + '</p>';
      return s;
    }

    if (!list.length) {
      rtcHtml = verdictCardHtml('gray', L, null,
        Object.assign({ kind: 'noCandidates' }, baseDetail));
    } else {
      var j = judgeLeak(list, conn);
      var hasComparable = publicRows.length > 0 && j.state !== 'gray';
      var detail = Object.assign({ kind: hasComparable ? 'judged' : 'noPublic' }, baseDetail);
      rtcHtml = verdictCardHtml(hasComparable ? j.state : 'gray', L, j, detail) + tableHtml();
    }
  }

  return { ipHtml: ipHtml, rtcHtml: rtcHtml };
}
function renderDiagHtml(data, labels) {
  var L = function (k) { return labels && Object.prototype.hasOwnProperty.call(labels, k) ? labels[k] : k; };
  var d = data || {};
  if (d.jsBroken) return '<span class="ipck-diag-bad">' + escHtml(L('diag.jsBroken')) + '</span>';
  if (!d.started) return '<span>' + escHtml(L('diag.idle')) + '</span>';
  var out = '';
  if (d.diag && d.diag.apiTimeout) out += '<span class="ipck-diag-bad">' + escHtml(L('diag.apiTimeout')) + '</span> ';
  else if (d.diag && d.diag.apiDown) out += '<span class="ipck-diag-bad">' + escHtml(L('diag.apiDown')) + '</span> ';
  else if (d.diag && d.diag.edgeMissing) out += '<span class="ipck-diag-bad">' + escHtml(L('diag.edgeMissing')) + '</span> ';
  else if (d.diag && d.diag.edgeOk) out += '<span class="ipck-diag-ok">' + escHtml(L('diag.edgeOk')) + '</span> ';
  return out || '<span>' + escHtml(L('common.error')) + '</span>';
}
window.IPCK_RENDER = { escHtml, flagImgHtml, renderResultBlocks, renderDiagHtml };
;
var __name = function (f, n) { try { Object.defineProperty(f, 'name', { value: n, configurable: true }); } catch (e) {} return f; };
var __defProp = function (o, k, d) { try { return Object.defineProperty(o, k, d); } catch (e) { return o; } };
var __defNormalProp = function (o, k, v) { try { o[k] = v; } catch (e) {} return o; };
var __publicField = function (o, k, v) { try { o[k] = v; } catch (e) {} return o; };
var __accessCheck = function () {};
var __copyProps = function (a, b) { try { return Object.assign(a, b); } catch (e) { return a; } };
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __spreadValues = function (a, b) { try { return Object.assign({}, a, b); } catch (e) { return a; } };
var __spreadArray = function (a, b) { try { return a.concat(b); } catch (e) { return a; } };
const SB_DBIP_URL = 'https://db-ip.com/';
const SB_LICENSE_URL = 'https://creativecommons.org/licenses/by/4.0/';
const SB_GEONAMES_URL = 'https://www.geonames.org/';
const SB_DBIP_LABEL = 'IP Geolocation by DB-IP';
function sbEsc(v) {
  return String(v == null ? '' : v)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}
function renderAttributionHtml(labels, ctx) {
  var L = function (k, d) { return labels && Object.prototype.hasOwnProperty.call(labels, k) ? labels[k] : (d || k); };
  var lib = ctx && ctx.lib;
  var ready = !!(lib && lib.status === 'ready');
  var ver = ready ? (lib.version || lib.buildMonth || '') : '';
  var verLine = ready
    ? '<span class="ipck-attr-version">' + sbEsc(L('attr.libReady', 'DB-IP Lite version')) + ' ' + sbEsc(ver) + '</span>'
    : '';
  // [v32 本轮变更] 站点版本号随署名常驻，手机端也能看到
  var buildLine = (ctx && ctx.appVersion)
    ? '<span class="ipck-build"> · ' + sbEsc(ctx.appVersion) + '</span>'
    : '';
  var out = '<div class="ipck-attr-block">' +
    '<b>' + sbEsc(L('attr.title', 'Data & licence credits')) + '</b> · ' +
    '<a href="' + SB_DBIP_URL + '" rel="noopener noreferrer" target="_blank">' + sbEsc(SB_DBIP_LABEL) + '</a> · ' +
    '<a href="' + SB_LICENSE_URL + '" rel="noopener noreferrer" target="_blank">' + sbEsc(L('attr.license', 'CC BY 4.0')) + '</a> · ' +
    sbEsc(L('attr.geonames', 'Some place names (c) GeoNames contributors (CC BY 4.0)')).replace('GeoNames contributors', '<a href="' + SB_GEONAMES_URL + '" rel="noopener noreferrer" target="_blank">GeoNames contributors</a>') +
    verLine + buildLine +
  '</div>';
  return out;
}
function buildSourceBar(data, ctx) {
  var items = [];
  var d = data || {};
  if (d.ip) items.push({ label: 'IP', source: d.ip.source, lib: d.ip.libVersion, at: d.ip.observedAt });
  if (d.rtc) items.push({ label: 'WebRTC', source: d.rtc.source, lib: 'browser ICE', at: d.rtc.observedAt });
  return { items: items, generatedAt: new Date().toISOString(), ctx: ctx || null };
}
function renderSourceBarHtml(bar, labels, ctx) {
  var out = '<div class="ipck-sb">';
  // [v32 本轮变更] 数据源 / 库版本 / 观测时间那串内部字段不再展示；
  // 页脚只保留 DB-IP 直链、CC BY 4.0、GeoNames 署名与库版本号。
  // 常驻：不因 items 为空、库未加载、撤回同意或重绘而消失。
  out += renderAttributionHtml(labels, ctx || (bar && bar.ctx) || null);
  out += '</div>';
  return out;
}
window.IPCK_SOURCE = { buildSourceBar, renderSourceBarHtml, renderAttributionHtml };
;
var __name = function (f, n) { try { Object.defineProperty(f, 'name', { value: n, configurable: true }); } catch (e) {} return f; };
var __defProp = function (o, k, d) { try { return Object.defineProperty(o, k, d); } catch (e) { return o; } };
var __defNormalProp = function (o, k, v) { try { o[k] = v; } catch (e) {} return o; };
var __publicField = function (o, k, v) { try { o[k] = v; } catch (e) {} return o; };
var __accessCheck = function () {};
var __copyProps = function (a, b) { try { return Object.assign(a, b); } catch (e) { return a; } };
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __spreadValues = function (a, b) { try { return Object.assign({}, a, b); } catch (e) { return a; } };
var __spreadArray = function (a, b) { try { return a.concat(b); } catch (e) { return a; } };

(function () {
  var L = window.IPCK_I18N || {};
  var page = window.IPCK_PAGE || {};
  // [v1.25] 国旗走 /flags/<cc>.svg 静态文件，页面不再携带旗表。
  // 原生兜底渲染不依赖 IPCK_RENDER，所以这里自带一份实现。
  function flagImg(code) {
    var s = String(code == null ? '' : code).trim().toUpperCase();
    if (!/^[A-Z]{2}$/.test(s) || s === 'ZZ') return '';
    return '<img class="flagimg" alt="' + s + '" title="' + s +
      '" src="/flags/' + s.toLowerCase() + '.svg"> ';
  }
  var LEGAL = ['about', 'privacy', 'terms', 'rights'];

  // [v31 本轮变更 ⑨] JS 异常一律在页面输出，禁止静默失败 / 页面空白
  function jsErrText(e) {
    return String((e && e.name) || 'Error') + ': ' + String((e && e.message) || e || 'unknown');
  }
  function showJsError(msg) {
    var d = document.getElementById('ipck-diag');
    if (d) d.innerHTML = '<span class="ipck-diag-bad">' + esc(msg) + '</span>';
    var e2 = document.getElementById('ipck-rtc-error');
    if (e2) { e2.hidden = false; e2.textContent = msg; }
  }
  function reportScriptError(raw) {
    try {
      showJsError(T('diag.scriptError', 'Script error: {err}').split('{err}').join(String(raw || 'unknown')));
    } catch (x) {}
  }
  window.addEventListener('error', function (ev) {
    reportScriptError((ev && ev.message) || 'unknown');
  });
  window.addEventListener('unhandledrejection', function (ev) {
    var r = ev && ev.reason;
    reportScriptError((r && r.message) || r || 'unhandled rejection');
  });

  if (page && LEGAL.indexOf(page.structure) >= 0) return;
  // [v33] 编排层收口：以下逻辑只服务 IP 归属 / WebRTC / 任意 IP 查询。

  var features = page.features || { ip: true, webrtc: false };
  // [v50-r2] 检测与「输入 IP 查询」各自独立：慢检测（全局代理下 WebRTC 等满 8s）
  //   不再吞掉查询，也不在结束后用本机结果覆盖查询结果。
  //   paintSeq 保证只有「最后一次用户操作」的结果落地。
  var runBusy = false;
  var lookupBusy = false;
  var paintSeq = 0;
  var btn = document.getElementById('ipck-run');
  var bar = document.getElementById('ipck-progress');
  var diag = document.getElementById('ipck-diag');
  // [v50] 冷启动加载离线库 + 全局网络转发绕路时，旧的 4 秒上限会把正常请求误判成超时。
  //   放宽到 12 秒，并对「超时 / 5xx」自动重试一次：第二个请求到的是已热 isolate，通常毫秒级返回。
  //   GET 幂等，不写任何服务端状态、不重复触发采集。
  var API_TIMEOUT_MS = 12000;
  // h9 · 任意 IP 输入区
  var input = document.getElementById('ipck-ip-input');
  var lookupBtn = document.getElementById('ipck-lookup-run');
  var lookupClear = document.getElementById('ipck-lookup-clear');

  function esc(v) {
    return String(v == null ? '' : v).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function T(k, d) { return Object.prototype.hasOwnProperty.call(L, k) ? L[k] : (d || k); }
  // h8 · 展示层中文译名：只在 zh-CN 生效，原始值放括号内，绝不改动数据。
  function geoCtx() {
    try { return (page.lang === 'zh-CN' && window.IPCK_GEO_ZH) ? window.IPCK_GEO_ZH : null; }
    catch (e) { return null; }
  }
  function loc(G, kind, v) {
    if (!G || v == null || v === '') return v;
    var raw = String(v);
    var mp = (G.map && G.map[kind]) || {};
    if (mp[raw]) return mp[raw] + ' (' + raw + ')';
    if (kind === 'isp' && G.orgKeys) {
      for (var z = 0; z < G.orgKeys.length; z++) {
        if (raw.toLowerCase().indexOf(String(G.orgKeys[z][0]).toLowerCase()) >= 0)
          return G.orgKeys[z][1] + ' (' + raw + ')';
      }
    }
    return raw;
  }
  // [v32 本轮变更] 版本号随署名常驻，撤回 / 重绘后仍在
  function sbCtx() { return { lib: page.lib || null, contact: page.contact || '', appVersion: page.version || '' }; }

  // h7：不依赖任何注入模块的 IP 兜底渲染。只要 /api/ip 回了 JSON，IP 就一定看得见。
  function fallbackIpHtml(data) {
    var d = data || {};
    if (!d.started) return '<div class="ipck-empty">' + esc(T('ov.empty', '尚未检测')) + '</div>';
    if (d.ipError || !d.ip) {
      return '<div class="ipck-notice"><b>' + esc(T('ip.apiUnreachableTitle', '接口未连通')) + '</b><p>' +
        esc(T('ip.apiUnreachableBody', '本次检测未能完成，请稍后重试。')) + '</p></div>';
    }
    var ip = d.ip;
    if (ip.queryMode === 'manual') return manualIpHtml(ip);
    if (ip.ip == null && ip.edgeOk === false) {
      return '<div class="ipck-notice"><b>' + esc(T('ip.edgeMissingTitle', '未取得本次连接 IP')) + '</b><p>' +
        esc(T('ip.edgeMissingBody', '当前请求未取得该信息，请稍后重试。')) + '</p></div>';
    }
    var f = ip.fields || {};
    var G = geoCtx();
    // h21 · 库有什么就显示什么：候选四项，值为空整块不渲染，绝不摆空框、绝不写占位。
    var rows = [
      ['ov.country', '国家', loc(G, 'country', f.country), f.country],
      ['ov.region', '地区', loc(G, 'region', f.region)],
      ['ov.asn', 'ASN', f.asn],
      ['ov.isp', '运营商', loc(G, 'isp', f.isp)],
      ['ov.networkType', '网络类型', f.networkType ? T('ov.networkType.' + f.networkType, f.networkType) : null],
      ['ov.networkRisk', '风险提示', f.networkRisk ? T('ov.networkRisk.' + f.networkRisk, f.networkRisk) : null]
    ];
    var out = subjectLine(ip, false) + '<div class="ipck-summary-ip"><span>' + esc(T('ov.ip', 'IP 地址')) + '</span><b>' +
      esc(ip.ip || T('state.notExposed', '浏览器未暴露')) + '</b></div>';
    out += '<div class="ipck-grid-fields">';
    for (var i = 0; i < rows.length; i++) {
      var v = rows[i][2];
      if (v == null || v === '') continue;
      var valHtml = esc(v);
      if (rows[i][0] === 'ov.country') valHtml = flagImg(rows[i][3]) + valHtml;
      out += '<div class="ipck-field"><span>' + esc(T(rows[i][0], rows[i][1])) + '</span><b>' + valHtml + '</b></div>';
    }
    out += '</div>';
    // [v32 本轮变更] 库版本 / 数据源 / 译名注明不外显，页脚署名已常驻
    if (ip.attribution && ip.attribution.url) {
      out += '<div class="ipck-attr"><a href="' + esc(ip.attribution.url) +
        '" rel="noopener noreferrer nofollow" target="_blank">' + esc(ip.attribution.label) + '</a> · ' +
        esc(ip.attribution.license) + '</div>';
    }
    return out;
  }

  // h9 · 查询对象标签：本机观测 / 用户输入的 IP，绝不混为一谈。
  function subjectLine(ip, manual) {
    var key = manual ? 'lookup.subjectManual' : 'lookup.subjectSelf';
    var fallback = manual ? 'Subject: the IP you entered' : 'Subject: this connection';
    return '<div class="ipck-subject' + (manual ? ' manual' : '') + '">' + esc(T(key, fallback)) + '</div>';
  }
  function attrHtml(ip) {
    if (!ip || !ip.attribution || !ip.attribution.url) return '';
    return '<div class="ipck-attr"><a href="' + esc(ip.attribution.url) +
      '" rel="noopener noreferrer nofollow" target="_blank">' + esc(ip.attribution.label) + '</a> · ' +
      esc(ip.attribution.license) + '</div>';
  }
  // h9 · 输入模式专用渲染：库未加载 / 无归属行 / 非法输入都给明确结论，不铺一排「未暴露」。
  function manualIpHtml(ip) {
    var out = subjectLine(ip, true);
    var st = ip.status;
    if (st === 'invalid') {
      return out + '<div class="ipck-notice"><p>' +
        esc(T('lookup.invalid', 'Not a valid IPv4 or IPv6 address. No request was made.')) + '</p></div>' + attrHtml(ip);
    }
    if (st === 'lib-not-loaded') {
      return out + '<div class="ipck-notice"><b>' + esc(T('lookup.libMissingTitle', '离线库未加载')) + '</b><p>' +
        esc(T('lookup.libMissing', 'Offline library not loaded.')) + '</p></div>' +
        '<p class="ipck-scope">' + esc(ip.message || '') + '</p>' + attrHtml(ip);
    }
    if (st === 'no-row') {
      return out + '<div class="ipck-summary-ip"><span>' + esc(T('ov.ip', 'IP 地址')) + '</span><b>' +
        esc(ip.ip || '') + '</b></div>' +
        '<div class="ipck-notice"><b>' + esc(T('lookup.noRowTitle', '该地址无公开归属数据')) + '</b><p>' +
        esc(T('lookup.noRow', 'No public attribution row.')) + '</p></div>' +
        attrHtml(ip);
    }
    var f = ip.fields || {};
    var G = geoCtx();
    // h21 · 同上：只渲染该次命中里真实有值的字段。
    var rows = [
      ['ov.country', '国家', loc(G, 'country', f.country), f.country],
      ['ov.region', '地区', loc(G, 'region', f.region)],
      ['ov.asn', 'ASN', f.asn],
      ['ov.isp', '运营商', loc(G, 'isp', f.isp)],
      ['ov.networkType', '网络类型', f.networkType ? T('ov.networkType.' + f.networkType, f.networkType) : null],
      ['ov.networkRisk', '风险提示', f.networkRisk ? T('ov.networkRisk.' + f.networkRisk, f.networkRisk) : null]
    ];
    out += '<div class="ipck-summary-ip"><span>' + esc(T('ov.ip', 'IP 地址')) + '</span><b>' + esc(ip.ip || '') + '</b></div>';
    out += '<div class="ipck-grid-fields">';
    for (var i = 0; i < rows.length; i++) {
      var v = rows[i][2];
      if (v == null || v === '') continue;
      var valHtml = esc(v);
      if (rows[i][0] === 'ov.country') valHtml = flagImg(rows[i][3]) + valHtml;
      out += '<div class="ipck-field"><span>' + esc(T(rows[i][0], rows[i][1])) + '</span><b>' + valHtml + '</b></div>';
    }
    out += '</div>';
    // [v32 本轮变更] 只保留必要提示，库版本与译名注明不外显
    out += '<p class="ipck-scope">' + esc(T('lookup.scopeNote', 'Results describe an IP range, not a person.')) + '</p>';
    return out + attrHtml(ip);
  }

  // [v48] 上次观测对照：只在浏览器本地保存上次实际看到的公网候选地址，供复测比对。
  //   不上传、不写服务端；零公网候选时不覆盖，避免把上一次的观测抹掉。
  //   清除浏览器本站数据即可删除，页面 runNotice 已明确告知。
  var BASE_KEY = 'Doviren.lastObserved.v1';
  function loadBaseline() {
    try {
      var raw = localStorage.getItem(BASE_KEY);
      if (!raw) return null;
      var j = JSON.parse(raw);
      return (j && Array.isArray(j.addresses)) ? j : null;
    } catch (e) { return null; }
  }
  function saveBaseline(data) {
    try {
      var rtc = data && data.rtc;
      if (!rtc || !rtc.supported || !Array.isArray(rtc.candidates)) return;
      var addrs = [];
      rtc.candidates.forEach(function (c) {
        if (!c || c.obfuscated || !c.address) return;
        if (c.type !== 'srflx' && c.type !== 'host') return;
        var a = String(c.address).split('%')[0].trim().toLowerCase();
        if (/.local.?$/.test(a) || !/^[0-9a-fA-F:.]+$/.test(a)) return;
        if (addrs.indexOf(a) < 0) addrs.push(a);
      });
      if (!addrs.length) return;
      localStorage.setItem(BASE_KEY, JSON.stringify({
        addresses: addrs,
        exitV4: rtc.connectionIpv4 || null,
        exitV6: rtc.connectionIpv6 || null,
        srflxCount: rtc.candidates.filter(function (c) { return c && c.type === 'srflx'; }).length,
        at: new Date().toISOString()
      }));
    } catch (e) {}
  }

  function clearResults() {
    paintSeq++;   // [v50-r2] 清除也是一次用户操作，正在跑的慢检测不得再覆盖清空态
    ['ip', 'rtc'].forEach(function (k) {
      var el = document.getElementById('ipck-' + k);
      if (el) el.innerHTML = '<div class="ipck-empty">' + esc(T('ov.empty', '尚未检测')) + '</div>';
    });
    try {
      var sb = document.getElementById('ipck-sourcebar');
      var S = window.IPCK_SOURCE;
      if (sb && S && typeof S.buildSourceBar === 'function' && typeof S.renderSourceBarHtml === 'function') {
        sb.innerHTML = S.renderSourceBarHtml(S.buildSourceBar({}, sbCtx()), L, sbCtx());
      }
    } catch (e) { /* 撤回时源条失败不影响结果清空 */ }
    if (diag) diag.innerHTML = esc(T('diag.idle', '尚未检测'));
    if (input) input.value = '';
  }
  var MODULES = ['IPCK_RENDER', 'IPCK_RTC', 'IPCK_SOURCE'];
  var CAPS = [
    ['IPCK_RENDER', 'renderResultBlocks'], ['IPCK_RENDER', 'renderDiagHtml'],
    ['IPCK_RTC', 'collectCandidates'],
    ['IPCK_SOURCE', 'buildSourceBar'], ['IPCK_SOURCE', 'renderSourceBarHtml']
  ];
  var missingMods = MODULES.filter(function (k) { return !window[k]; });
  var missingFns = CAPS.filter(function (c) {
    return !window[c[0]] || typeof window[c[0]][c[1]] !== 'function';
  }).map(function (c) { return c[0] + '.' + c[1]; });

  function setRunUI(on) {
    if (bar) bar.hidden = !on;
    if (btn) {
      btn.disabled = on;
      btn.textContent = on ? (T('shell.running', 'Running') || 'Running') : (T('shell.run', 'Run') || 'Run');
    }
  }
  function setLookupUI(on) {
    if (lookupBtn) {
      lookupBtn.disabled = on;
      lookupBtn.textContent = on ? (T('lookup.running', 'Looking up…') || 'Looking up…') : (T('lookup.run', 'Look up') || 'Look up');
    }
    if (input) input.disabled = on;
  }
  function errText(e) {
    return String((e && e.name) || 'Error') + ': ' + String((e && e.message) || e || 'unknown');
  }
  function setDiag(html) { if (diag) diag.innerHTML = html; }
  function badDiag(msg) {
    setDiag('<span class="ipck-diag-bad">' + esc(msg) + '</span>');
  }

  // h7：四段独立。任何一段抛错都只影响自己，IP 永远先落地。
  function paint(data) {
    var errs = [];
    var gaps = [];
    var manual = !!(data.ip && data.ip.queryMode === 'manual');

    // 段 1：IP 原生兜底（零模块依赖）
    try {
      var ipEl = document.getElementById('ipck-ip');
      if (ipEl) ipEl.innerHTML = fallbackIpHtml(data);
    } catch (e) { errs.push('ip-fallback ' + errText(e)); }

    // 段 2：富渲染增强（失败保留段 1 的 IP）。
    // h9：手动查询由段 1 独占，避免富渲染把「库未加载 / 无归属行」盖成一排「未暴露」。
    if (!manual) {
      try {
        var R = window.IPCK_RENDER;
        if (R && typeof R.renderResultBlocks === 'function') {
          var blocks = R.renderResultBlocks(data, L, page.mode || 'overview');
          ['ip', 'rtc'].forEach(function (k) {
            var el = document.getElementById('ipck-' + k);
            if (el && blocks && blocks[k + 'Html']) el.innerHTML = blocks[k + 'Html'];
          });
        }
        if (R && typeof R.renderDiagHtml === 'function') {
          setDiag(R.renderDiagHtml(data, L));
        }
      } catch (e) { errs.push('render ' + errText(e)); }
      // [v50-r2] 富渲染会盖掉段 1 的「查询对象」标注，补回去：
      //   本机检测必须一眼可辨，不能再和「输入的 IP」混成同一张卡。
      try {
        var ipEl2 = document.getElementById('ipck-ip');
        if (ipEl2 && data.ip && !ipEl2.querySelector('.ipck-subject')) {
          ipEl2.insertAdjacentHTML('afterbegin', subjectLine(data.ip, false));
        }
      } catch (e) { errs.push('subject ' + errText(e)); }
    }

    // 段 3：底部来源条 + 常驻署名
    try {
      var S = window.IPCK_SOURCE;
      var sb = document.getElementById('ipck-sourcebar');
      if (S && sb && typeof S.buildSourceBar === 'function' && typeof S.renderSourceBarHtml === 'function') {
        sb.innerHTML = S.renderSourceBarHtml(S.buildSourceBar(data, sbCtx()), L, sbCtx());
      } else if (S && sb) {
        gaps.push('IPCK_SOURCE.buildSourceBar/renderSourceBarHtml');
      }
    } catch (e) { errs.push('sourcebar ' + errText(e)); }

    // 段 4：诊断条补真实异常（不再吞）；缺函数运行时重算，避免加载后版本错配被漏报
    try {
      CAPS.forEach(function (c) {
        if (!window[c[0]] || typeof window[c[0]][c[1]] !== 'function') {
          if (gaps.indexOf(c[0] + '.' + c[1]) < 0) gaps.push(c[0] + '.' + c[1]);
        }
      });
    } catch (e) { /* 自检本身失败不影响结果 */ }
    var ipOk = !!(data.ip && !data.ipError && data.ip.ip != null && data.ip.ip !== '');
    if (errs.length && !ipOk) {
      badDiag(T('diag.renderFail', '结果显示异常，请刷新重试'));
    } else if (errs.length && ipOk) {
      // h8：真实观测值已落地，增强层异常只记进 console，不再弹红条干扰用户。
      try { if (window.console && console.warn) console.warn('[Doviren] enhancement skipped: ' + errs.join(' | ')); } catch (e) {}
      setDiag('<span class="ipck-diag-ok">' + esc(T('diag.enhancedFallback', '检测完成')) + '</span>');
    } else if (gaps.length) {
      setDiag('<span class="ipck-diag-ok">' + esc(T('diag.enhancedFallback', '检测完成')) + '</span>');
    }
  }

  function fetchJsonOnce(path) {
    return new Promise(function (resolve, reject) {
      var ctl = (typeof AbortController !== 'undefined') ? new AbortController() : null;
      var settled = false;
      var timer = setTimeout(function () {
        if (settled) return;
        settled = true;
        if (ctl) { try { ctl.abort(); } catch (e) {} }
        reject(new Error('timeout'));
      }, API_TIMEOUT_MS);
      var opts = { cache: 'no-store' };
      if (ctl) opts.signal = ctl.signal;
      fetch(path, opts).then(function (r) {
        if (!r.ok) throw new Error('status-' + r.status);
        return r.json();
      }).then(function (j) {
        if (settled) return;
        settled = true; clearTimeout(timer); resolve(j);
      }).catch(function (e) {
        if (settled) return;
        settled = true; clearTimeout(timer); reject(e);
      });
    });
  }
  function fetchJson(path) {
    return fetchJsonOnce(path).catch(function (e) {
      var msg = String((e && e.message) || e || '');
      // 本文件是模板字符串，正则里不写反斜杠转义，避免外层吞掉。
      if (!/timeout|status-5/.test(msg)) throw e;
      return fetchJsonOnce(path);
    });
  }
  function probe(path, key) {
    return fetchJson(path).then(function (v) { return { key: key, ok: true, v: v }; })
      .catch(function (e) { return { key: key, ok: false, err: String((e && e.message) || e) }; });
  }

  // h7：WebRTC 未启用时不调用采集器，连 RTCPeerConnection 都不创建。
  function rtcDisabled() {
    return Promise.resolve({
      supported: false, candidates: [], reason: 'not available',
      source: 'none', observedAt: new Date().toISOString(), enabled: false
    });
  }

  // [v50-r3] 兑现页面文案：输入框里有地址时，点「开始检测」也只查这个地址，
  //   不再跑 8 秒 WebRTC 本机检测、不再把本机出口 IP 当成结果渲染。
  //   输入框留空才走本机检测；输入不合法给明确提示，不偷偷回退到查本机。
  //   查询期间本机检测若还在跑，paintSeq 保证慢检测结束后不会覆盖本次查询结果。
  async function run() {
    var raw = input ? String(input.value || '').trim() : '';
    if (raw !== '') {
      if (!plausibleIp(raw)) {
        badDiag(T('lookup.invalid', 'Not a valid IPv4 or IPv6 address. No request was made.'));
        return;
      }
      return runLookup();
    }
    if (runBusy) return;
    runBusy = true;
    var mySeq = ++paintSeq;
    setRunUI(true);
    if (mySeq === paintSeq) setDiag('<span>' + esc(T('shell.checking', '正在检测…')) + '</span>');
    var data = { ip: null, rtc: null, started: true, jsBroken: false, diag: {} };
    var runError = null;   // [v31] WebRTC 主流程异常，paint 之后在页面输出

    try {
      var rtcTask = features.webrtc
        ? (window.IPCK_RTC && typeof window.IPCK_RTC.collectCandidates === 'function'
            ? window.IPCK_RTC.collectCandidates({ timeoutMs: 8000 }).catch(rtcDisabled)
            : rtcDisabled())
        : rtcDisabled();

      var res = await Promise.all([
        probe('/api/health', 'health'),
        probe('/api/ip', 'ip'),
        probe('/api/selfcheck', 'selfcheck'),
        rtcTask
      ]);
      var h = res[0], a = res[1], sc = res[2];
      data.rtc = res[3];
      if (sc.ok && sc.v && typeof sc.v === 'object') {
        data.rtc = Object.assign({}, data.rtc, {
          connectionIp: sc.v.ip || null,
          connectionIpVersion: sc.v.ipVersion || null,
          connectionIpv4: sc.v.ipv4 || (sc.v.ipVersion === 4 ? sc.v.ip : null) || null,
          connectionIpv6: sc.v.ipv6 || (sc.v.ipVersion === 6 ? sc.v.ip : null) || null,
          connectionColo: sc.v.colo || null
        });
      }

      var timedOut = [h, a].some(function (x) { return x && !x.ok && /timeout/.test(x.err || ''); });
      if (h.ok && h.v && h.v.ok === true) {
        // [v1.35] /api/health 已收敛为 5 字段，不再带 edge.hasCfConnectingIp。
        // 改用 /api/ip 自带的 edgeOk（后端按 cf-connecting-ip 头判定）作为唯一判据，
        // 否则会出现「下面已查出 IP、上面却报未取得本次连接 IP」的自相矛盾。
        var ipProbeOk = !!(a.ok && a.v && typeof a.v === 'object' && ('ip' in a.v));
        var eo = !!(ipProbeOk && a.v.edgeOk);
        data.diag = { apiDown: false, apiTimeout: false, edgeOk: eo, edgeMissing: !!(ipProbeOk && !eo), version: h.v.version };
      } else {
        data.diag = { apiDown: true, apiTimeout: timedOut, edgeOk: false, edgeMissing: false };
      }
      if (a.ok && a.v && typeof a.v === 'object' && ('ip' in a.v)) {
        // [v1.35] 不再覆盖 /api/ip 返回的权威 edgeOk。
        data.ip = a.v;
      } else {
        data.ip = null; data.ipError = true;
      }
    } catch (e) {
      runError = jsErrText(e);
      data.diag = { apiDown: true, apiTimeout: false, edgeOk: false, edgeMissing: false };
    } finally {
      data.baseline = loadBaseline();   // 先取「上次」，再渲染，才会形成前后对照
      // [v50-r2] 期间用户又点了「查询该 IP」，慢检测结束后不再覆盖查询结果。
      if (mySeq === paintSeq) paint(data);
      saveBaseline(data);               // 本次观测留给下一次复测
      if (runError && mySeq === paintSeq) reportScriptError(runError);   // [v31] 不静默失败
      runBusy = false;
      setRunUI(false);
    }
  }

  // h9 · 任意 IP 查询：前端只做粗校验，严格解析由服务端 ipKind 完成；
  // 不合法就不发请求，避免把随手输入当成查询行为记录下来。
  function plausibleIp(s) {
    if (!s || s.length > 64) return false;
    // 注意：本文件是模板字符串，正则里的反斜杠会被外层吞掉，故一律不用带转义的正则。
    for (var i = 0; i < s.length; i++) {
      if (!/[0-9a-fA-F:.]/.test(s.charAt(i))) return false;
    }
    if (s.indexOf(':') >= 0) return true;
    var p = s.split('.');
    if (p.length !== 4) return false;
    for (var j = 0; j < 4; j++) {
      if (!/^[0-9]{1,3}$/.test(p[j]) || Number(p[j]) > 255) return false;
    }
    return true;
  }
  async function runLookup() {
    if (!input) return;
    // [v50-r2] 不再共用检测的锁：即使本机检测还在等 WebRTC，查询也立刻执行。
    if (lookupBusy) {
      setDiag('<span>' + esc(T('lookup.busy', '上一次查询还在进行，请稍候再点一次。')) + '</span>');
      return;
    }
    var raw = String(input.value || '').trim();
    if (!plausibleIp(raw)) {
      badDiag(T('lookup.invalid', 'Not a valid IPv4 or IPv6 address. No request was made.'), '');
      return;
    }
    lookupBusy = true;
    var mySeq = ++paintSeq;
    var say = function (html) { if (mySeq === paintSeq) setDiag(html); };
    var sayBad = function (txt) { if (mySeq === paintSeq) badDiag(txt); };
    setLookupUI(true);
    say('<span>' + esc(T('lookup.running', 'Looking up…')) + '</span>');
    try {
      var j = await fetchJson('/api/lookup?ip=' + encodeURIComponent(raw));
      var data = {
        ip: j, rtc: null, started: true, jsBroken: false,
        diag: { apiDown: false, apiTimeout: false, edgeOk: true, edgeMissing: false, version: page.version }
      };
      if (mySeq === paintSeq) {
        paint(data);
        // [v50-r3] 输入查询不跑 WebRTC，把本机检测面板复位，避免残留上一次的候选结果。
        var rtcEl = document.getElementById('ipck-rtc');
        if (rtcEl) rtcEl.innerHTML = '<div class="ipck-empty">' +
          esc(T('lookup.rtcSkipped', '本次仅查询输入地址，未做本机检测')) + '</div>';
      }
      if (j.status === 'ok') {
        say('<span class="ipck-diag-ok">' + esc(T('lookup.diagOk', '✓ 查询完成')) +
          ' · ' + esc(raw) + '</span>');
      } else if (j.status === 'lib-not-loaded') {
        say('<span class="ipck-diag-warn">' + esc(T('lookup.diagLib', '⚠ 离线库未加载，输入查询不可用')) + '</span>');
      } else if (j.status === 'no-row') {
        say('<span>' + esc(T('lookup.noRowTitle', '该地址无公开归属数据')) + '</span>');
      } else {
        sayBad(T('lookup.invalid', 'Not a valid IPv4 or IPv6 address. No request was made.'));
      }
    } catch (e) {
      sayBad(T('diag.apiDown', '服务暂时不可用，请稍后重试'));
    } finally {
      lookupBusy = false;
      setLookupUI(false);
    }
  }

  if (btn) btn.addEventListener('click', run);
  if (lookupBtn) lookupBtn.addEventListener('click', runLookup);
  if (input) input.addEventListener('keydown', function (e) {
    if (e.key === 'Enter') { e.preventDefault(); runLookup(); }
  });
  if (lookupClear) lookupClear.addEventListener('click', function () {
    clearResults();
  });
  // 刻意不注册 DOMContentLoaded / load 自动执行：一律等用户点按钮。
})();

