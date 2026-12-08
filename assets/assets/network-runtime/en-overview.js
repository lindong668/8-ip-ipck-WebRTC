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
window.IPCK_I18N = {"diag.scriptError":"Page script error: {err}","shell.brand":"Doviren","shell.tagline":"Network status and DNS checks, no logs","shell.nav.dashboard":"Overview","shell.nav.network":"IP Lookup","shell.nav.rtc":"WebRTC Leaks","shell.nav.about":"About","shell.nav.privacy":"Privacy","shell.nav.terms":"Terms","shell.nav.rights":"Your rights","shell.nav.history":"History","shell.nav.settings":"Settings","shell.run":"Run diagnostics","shell.running":"Running…","shell.checking":"Running your check…","shell.waiting":"Idle · no requests sent yet","shell.source":"Data source","shell.lib":"Library","shell.observed":"Observed","shell.langSwitch":"简体中文","shell.foot":"","diag.idle":"Not tested yet","diag.edgeOk":"Connection check complete","diag.edgeMissing":"Could not obtain your connection IP. Please try again.","diag.apiDown":"Service temporarily unavailable. Please try again.","diag.apiTimeout":"First check is loading the offline library and has been retried. Tap Check again if it still times out.","diag.renderFail":"Results could not be displayed. Please reload.","diag.enhancedFallback":"Connection check complete","ip.crossField":"Field","ip.crossEdge":"Connection side (not used)","ip.crossLibrary":"Library","diag.jsBroken":"Page did not finish loading. Please reload.","ov.title":"IP Lookup","ov.subtitle":"Your own public IP and its public attribution, plus the candidate addresses the browser actually produced in this run","ov.ip":"IP address","ov.country":"Country","ov.region":"Region","ov.asn":"ASN","ov.isp":"Operator","ov.networkType":"Network type","ov.networkType.residential":"Likely residential","ov.networkType.datacenter":"Likely datacenter","ov.networkType.mobile":"Likely mobile","ov.networkType.enterprise":"Likely enterprise/institution","ov.networkType.unknown":"Unknown","ov.networkRisk":"Risk note","ov.networkRisk.lower":"Lower (residential is usually cleaner)","ov.networkRisk.medium":"Medium (mobile/enterprise exits are often shared)","ov.networkRisk.higher":"Higher (datacenter IPs are often flagged)","ov.networkRisk.unknown":"Unknown (cannot tell)","ov.tz":"Timezone","ov.sectionIp":"IP attribution","ov.sectionRtc":"WebRTC test details (ICE candidate list)","ov.empty":"Not tested yet. Click “Run diagnostics” — only values actually observed will appear here.","ip.title":"IP Lookup","ip.subtitle":"Public attribution for your own IP or any IPv4 / IPv6 you enter. The lookup runs in this page and your input is not sent to other websites","ip.label":"Public IP","ip.field.country":"Country","ip.field.region":"Region","ip.field.city":"City (library estimate)","ip.field.asn":"ASN","ip.field.isp":"Operator","ip.field.tz":"Timezone","ip.methodTitle":"About this lookup","ip.method1":"The IP you enter is used only for this lookup. It is not uploaded to other websites and is not used for advertising or profiling.","ip.method2":"Country, region, ASN and operator are public attribution details of an IP range. They describe the address block, not a person.","ip.method3":"Fields with no matching record are not shown, and no approximate values are filled in. Results are for self-check only.","ip.method4":"","ip.precisionBody":"Precision: country / ASN / ISP are library mapping fields; region appears only when the library row has one. Columns the library does not carry are not rendered at all — no approximations. If the library is missing, the page says \"version unknown\".","ip.apiUnreachableTitle":"Check could not be completed","ip.apiUnreachableBody":"The first lookup is loading the offline library and has been retried. Tap Check again if it still times out. No results are invented.","ip.edgeMissingTitle":"Could not obtain your connection IP","ip.edgeMissingBody":"The connection IP could not be obtained for this request. Please try again shortly. No result is ever invented.","ip.unified":"","ip.crossMatch":"Library fields agree: self and entered-IP modes hit the same offline library","ip.crossMismatch":"Library fields disagree: differing fields are listed side by side; we do not pick one for you","ip.crossNone":"Offline library not loaded · no attribution returned (version unknown)","ip.crossNoneBody":"The DB-IP Lite offline library ships with this site and is updated regularly; its version and observation time appear here. No library value is invented while it is unloaded.","ip.libMissing":"Offline library not loaded · version unknown","ip.libReady":"Offline library loaded","rtc.title":"WebRTC Leak Test","rtc.subtitle":"Which candidate addresses a browser may provide to a page, and how to compare each one with the egress of this connection","rtc.col.type":"Type","rtc.col.address":"Address","rtc.col.network":"Network","rtc.col.status":"Status","rtc.public":"Public (srflx)","rtc.publicHost":"Local public","rtc.private":"Private","rtc.notExposed":"Not exposed by browser","rtc.unsupported":"This browser does not expose candidate gathering, so no list is available for this run. See the method and precision notes below.","rtc.methodTitle":"How it works & how to read it","rtc.runNotice":"Note: clicking Run diagnostics means you explicitly agree that this tool reads your public IP and WebRTC network candidate addresses for a local network self-check; all data from this check is shown in the current browser page only and is never uploaded or stored on a server. This page also keeps the public addresses observed in the previous run in this browser's local storage for comparison on a re-test; clearing site data removes them.","rtc.method1":"Several RTCPeerConnections are created only when you click \"Run diagnostics\", probing multiple public STUN endpoints (different hosts and ports) concurrently; candidates are read from onicecandidate. No camera or microphone permission is requested.","rtc.method2":"Modern browsers replace host private addresses with temporary names ending in .local; private addresses and temporary names are excluded from the comparison. When unavailable we state \"Not exposed by browser\" instead of guessing 192.168.x.","rtc.method3":"Only this run's observations are reported: srflx public reflexive addresses and host public addresses are compared with the connection exit separately for IPv4 and IPv6, never across versions. Any same-version public address differing from the exit is reported as \"WebRTC leak detected\"; when all match, \"No WebRTC leak detected\".","rtc.method4":"One endpoint not answering does not mean the whole path is blocked, which is why several endpoints are probed concurrently. relay is a TURN relay address, shown in the table only and never used in the decision. If no public candidate was received, or the same-version exit is missing, this run is reported as \"Cannot determine whether a leak occurred\"; no verdict is forced.","rtc.precisionBody":"Only candidates actually produced by the browser in this run are listed; the decision compares public candidates with the same-version connection exit. relay is excluded and a zero-candidate run is never guessed at. A different address is reported as a leak, a match as no leak detected, and no comparable address as undetermined.","state.observed":"Observed","state.notExposed":"Not exposed by browser","state.noLibField":"Not carried by this library","state.leak":"Leak detected","state.private":"Private","state.secure":"OK","common.error":"Collection failed, please retry","common.retry":"Retry","common.404":"Page not found","common.backHome":"Back to overview","privacy.title":"Privacy policy & data processing notice","privacy.subtitle":"Article 13 GDPR disclosures · applies to the IP lookup currently enabled on this site","privacy.nav":"Privacy","privacy.sectionTitle":"Data processing notice (GDPR Art.13, itemised)","privacy.p1":"1. Controller and contact: the controller is Doviren (hub.piccalc.com), operated by the same individual site owner behind Doviren and Doviren. Privacy requests, complaints, corrections and rights requests all go to akk@dds.lxi.be (a mailto link is provided on this page). We normally reply within 3–7 working days; the statutory deadline is one month (GDPR Art.12(3)). The controller’s legal name and postal address are available on written request to that address.","privacy.p2":"2. Purpose and legal basis: clicking \"Run diagnostics\" means you explicitly agree that we process data solely to show you network attribution information. Both entry points — echoing the public IP of this connection, and an IP address you enter yourself — pass only that IP string to the local offline library to resolve the public attribution of the IP range. Cloudflare edge country / region / ASN metadata is never used for attribution. Legal basis is consent under GDPR Art.6(1)(a); you may stop using the tool at any time, and stopping does not affect the lawfulness of prior processing. We do not use the data for advertising, profiling, analytics or any secondary purpose.","privacy.p3":"3. Categories of data: the source IP of this request (cf-connecting-ip), one IP string you enter yourself, and the public attribution fields (country / region / ASN / operator, etc.) returned by the offline library. We do not read or use Cloudflare edge geolocation metadata. An entered-IP lookup returns only the public attribution row for that IP range; it does not return, infer or link the identity of any natural person using that address. We do not collect names, accounts, device fingerprints, cookie identifiers or precise GPS location, and we provide no identity-resolution or people-location service. Browser candidate addresses are produced and displayed only inside your browser and are not collected server-side.","privacy.p4":"4. Recipients and subprocessors: Cloudflare, Inc. (USA; edge network and Workers runtime, acting as processor) supplies only the connecting IP string and hosts the site; attribution fields never come from the edge. DB-IP and GeoNames are copyright holders of offline static datasets and receive no visitor data at runtime. IP attribution lookups do not send the queried IP to any third party, and no advertising or analytics requests are made. The browser-exposed-address self-check runs only when you click Run diagnostics: the browser opens one connection to a standard STUN endpoint to obtain a public reflexive address. That connection is made by the browser itself; this site neither receives nor stores the candidate addresses, which are displayed only in your browser and never uploaded.","privacy.p5":"5. International transfers: Cloudflare is a US company and edge nodes may sit outside the EEA. Transfers rely on Cloudflare's current Data Processing Addendum (DPA) and the Standard Contractual Clauses (SCC) / EU-US Data Privacy Framework (DPF) mechanisms it publishes. The applicable mechanism is governed by Cloudflare's current DPA, a copy of which can be requested at the contact address. The offline library is provided as static site data (static library data only) and is read only internally at runtime; they create no transfer of personal data to any third party.","privacy.p6":"6. Retention: responses are Cache-Control: no-store. The Worker writes no logs; static files provided with the site hold the offline library only and never store visitor personal data; no database is used. Which IP you entered and what it resolved to are never recorded server-side; server-side retention of personal data is zero. No consent state or check record is written to browser storage; nothing is uploaded or kept server-side.","privacy.p7":"7. Your rights: access, rectification, erasure, restriction, portability, withdrawal of consent, objection, and complaint to your supervisory authority. Because we retain no server-side copy, most requests will be answered as “no retained data”; we still provide the single intake address akk@dds.lxi.be and a response deadline of no more than one month. See the {{rights}} page for how to exercise them.","privacy.p8":"8. Accuracy & corrections: country / ASN / ISP are library mappings; region appears only when the library row has one, and columns the library lacks are not shown. On a shared or multi-hop network the result describes the public attribution of that network. If a result is clearly wrong, write to akk@dds.lxi.be or use the DB-IP correction channel; we do not hide behind a disclaimer.","privacy.p9":"9. Automated decisions and children: no profiling, no automated decisions with legal effect, no service directed at children, no intentional collection of data from users under 16.","privacy.p10":"10. Licence and attribution: this site's geodata uses DB-IP Lite (CC BY 4.0), which includes place names from GeoNames (CC BY 4.0). Every page that displays or uses its results carries a persistent \"IP Geolocation by DB-IP\" link back to db-ip.com, together with the CC BY 4.0 licence link and the GeoNames credit. Data is indexed and reformatted only; original values are unchanged.","privacy.p11":"11. Consent records and evidence: clicking \"Run diagnostics\" means you explicitly agree to the processing scope shown below the button. No consent receipt is generated, nothing is written to local storage, and the server keeps no consent record. You may close the page at any time to stop this self-check.","privacy.p12":"12. Effective date and changes: effective 2026-11-14. If features, purposes or recipients change, we will update this page and the {{terms}} page and republish the processing scope below the check button.","about.title":"About","about.subtitle":"What Doviren is, where its data comes from, what it offers and what it does not","about.nav":"About","about.sectionTitle":"About Doviren","about.p1":"Doviren (hub.piccalc.com) is an independent network self-check site for Chinese- and English-speaking visitors, operated independently, with one shared contact address: akk@dds.lxi.be.","about.p2":"The features available now are IP attribution and the browser-exposed-address self-check. IP attribution echoes the connecting public IP and the country / ASN / ISP fields found in the offline library (only fields with an actual value are shown; columns the library lacks are not rendered). After you click \"Run diagnostics\", the browser-exposed-address page lists the candidates actually produced in that run.","about.p3":"Self lookup and entered-IP lookup both read the same offline DB-IP Lite (City-Lite + ASN-Lite) library deployed with the site. The Cloudflare edge supplies only the connecting IP string; its country / region / ASN metadata is not used for attribution (it is a connection-side routing view and may disagree with IP-range registration). The library is updated monthly and the page shows an auditable version and build month. IP attribution lookups are entirely local: the connecting IP is used only for the on-screen result and is never stored. The browser-exposed-address self-check opens one connection from your browser to a standard STUN endpoint; see the {{privacy}}.","about.p4":"This site writes no logs, stores no personal data, loads no ads, loads no analytics, uses no cookie identifiers, and provides no identity-resolution or people-location service; an entered-IP lookup returns only public IP-range attribution and never identifies the person using that address. Every check runs only after you actively click \"Run diagnostics\".","about.p5":"Country / ASN / ISP are library mapping fields; region appears only when the library row has one. Columns the library lacks are not rendered and no approximations are filled in. A monthly library can lag newly allocated ranges by up to one month.","about.p6":"Licence and credits: offline data © DB-IP (CC BY 4.0); some place names © GeoNames contributors (CC BY 4.0). The required link and full credit are persistent in the footer of every result page. See {{terms}} and {{privacy}}.","terms.title":"Terms of Use","terms.subtitle":"Permitted use, precision limits, attribution and liability — please read before using the site","terms.nav":"Terms","terms.sectionTitle":"Terms of Use","terms.p1":"1. Scope: the site provides IP attribution \"as is\": it echoes the public IP of this connection or one IPv4 / IPv6 address you enter yourself, and resolves the public attribution of that IP range from the local offline library only. Cloudflare edge metadata is not used. It is not a people-geolocation, identity-resolution, forensic or security-audit service, and library estimates are not warranted to identify a specific address or person.","terms.p2":"2. Permitted use: verifying the public address and attribution of your own connection, troubleshooting public network paths, general network debugging and learning. Commercial use is permitted, provided the results are never the sole basis for a decision with legal or financial effect on another person.","terms.p3":"3. Prohibited use: identifying a specific household, residence or natural person; credit, insurance, employment, tenancy or government-licensing eligibility decisions governed by the FCRA or similar rules; harassment, tracking or locating other people. An entered-IP lookup returns only public IP-range attribution and never identifies the person using that address. Automated bulk requests that exceed the rate limit are also prohibited.","terms.p4":"4. Precision: country / ASN / ISP are library mappings for an IP range; region appears only when the library row has one. Columns the library lacks are not shown and no approximations are generated. A monthly library can lag newly allocated ranges by up to one month; on a shared or multi-hop network the observed subject is that network’s public address, not your device.","terms.p5":"5. Third-party rights and attribution: offline geodata © DB-IP, licensed CC BY 4.0, including place names from GeoNames (CC BY 4.0). DB-IP’s licence condition requires a link back to db-ip.com on every page that displays or uses its results; this site keeps that link permanently in the footer of every result page and every legal page, along with the CC BY 4.0 licence link and the GeoNames credit. The data is only reformatted (sorted, adjacent identical ranges merged); original values are unchanged and the modification is disclosed.","terms.p6":"6. On the “competing API” clause: DB-IP’s paid-product terms prohibit using the database to offer a competing commercial IP geolocation API, but that clause expressly does not apply to the free downloads licensed under CC BY 4.0. This site uses the free Lite databases offline, returns results only to the visitor who made the lookup, and offers no IP geolocation API or bulk lookup service.","terms.p7":"7. No warranty: neither DB-IP nor this site gives any express or implied warranty; data is provided “as is”. If you find a clear error, email akk@dds.lxi.be or use DB-IP’s own correction form; we verify and refresh the index rather than editing an observation to match an expectation.","terms.p8":"8. Privacy and consent: see {{privacy}} for processing and {{rights}} for exercising your rights. Clicking \"Run diagnostics\" means you have read and agree to the processing scope published below the button; no check request is sent before that click.","terms.p9":"9. Changes and contact: effective 2026-11-14. This page is updated before any change to features, terms or recipients. Questions go to akk@dds.lxi.be; we normally reply within 3–7 working days.","rights.title":"Your data rights","rights.subtitle":"Access, erasure, withdrawal, complaints and result corrections, and how we respond","rights.nav":"Data rights","rights.sectionTitle":"Data subject rights and how to exercise them","rights.p1":"1. You have the rights of access, rectification, erasure, restriction, portability, withdrawal of consent, objection, and complaint to a supervisory authority under GDPR Art.15–21 and Art.77.","rights.p2":"2. Single intake address: akk@dds.lxi.be (a ready-to-use mailto link is on this page). We normally reply within 3–7 working days; the statutory deadline is one month (GDPR Art.12(3)). If an extension is needed we will tell you why within that month.","rights.p3":"3. Zero retention: the server writes no logs; static files provided with the site hold the offline library only and store no visitor data; responses are no-store. Most access / erasure / portability requests will therefore be answered as \"no retained server-side personal data\". We will not refuse to handle a request simply because no data is retained.","rights.p4":"4. Withdrawing consent: you may close the page and stop using the tool at any time. No consent record is kept and no check data is retained in browser storage. Stopping does not affect the lawfulness of processing already carried out.","rights.p5":"5. Evidence of consent: no consent receipt is generated and no consent record is kept. Clicking \"Run diagnostics\" constitutes consent; the processing scope is defined by the notice below the button and the {{privacy}} page.","rights.p6":"6. Correcting a result: for a clearly wrong country / region / ASN, email akk@dds.lxi.be with the observation time, IP and expected value; for the underlying dataset you may also use DB-IP’s correction form. We correct verifiable facts only — an observation is never rewritten to match an expectation.","rights.p7":"7. Complaints: if you believe processing breaches the GDPR, you may complain to the supervisory authority of your habitual residence, place of work, or the place of the alleged infringement; the EDPB publishes the list of EEA authorities. You are also welcome to contact us first at the address above.","rights.p8":"8. US visitors: under CCPA/CPRA we do not sell or share personal information and do not engage in cross-context behavioural advertising. No advertising cookies or analytics identifiers are used, and Global Privacy Control (GPC) signals are respected (we collect no data on the basis of them either).","legal.effective":"Effective 2026-11-14","legal.contactLabel":"Shared contact address","legal.back":"Back to overview","legal.links":"Related pages: {{about}} · {{privacy}} · {{terms}} · {{rights}}","method.title":"Method & precision limits","attr.title":"Data & licence credits","attr.dbip":"IP Geolocation by DB-IP","attr.license":"CC BY 4.0","attr.geonames":"Some place names © GeoNames contributors (CC BY 4.0)","attr.modified":"Data is indexed and reformatted only; original values are unchanged.","attr.libReady":"DB-IP Lite version","attr.libMissing":"Offline library not loaded · version unknown (no values invented)","attr.licenseNote":"This link is permanent on every page that displays or uses DB-IP data, as its licence requires.","lookup.title":"Look up any IP","lookup.placeholder":"Enter an IPv4 or IPv6 address, e.g. 8.8.8.8 or 240e:37b::1","lookup.run":"Look up","lookup.clear":"Clear","lookup.hint":"With an address entered, both Run diagnostics and Look up will look up that address only. Leave this empty and click Run diagnostics to check your own connection. The lookup runs in this page, sends your input to no other website, and keeps no record of what you looked up.","lookup.rtcSkipped":"Address lookup only; your connection was not checked this time","lookup.invalid":"Not a valid IPv4 or IPv6 address. No request was made.","lookup.subjectManual":"Subject: the IP you entered (result from this page)","lookup.subjectSelf":"Subject: the IP of this connection (result from this page)","lookup.libMissingTitle":"Offline library not loaded","lookup.libMissing":"The offline DB-IP Lite library is not loaded, so entered-IP lookup is unavailable; self lookup likewise never invents a value. While unloaded the page says so and returns no guessed value.","lookup.noRowTitle":"No public attribution row","lookup.noRow":"The loaded library build has no public attribution row covering this address. Reserved, private and newly allocated ranges commonly have none. This is a real result, not a failure.","lookup.running":"Looking up…","lookup.busy":"A lookup is still in progress. Please try again shortly.","lookup.diagOk":"Lookup complete","lookup.diagLib":"Offline library not loaded - entered-IP lookup unavailable","lookup.scopeNote":"Results describe an IP range, not the person using it; columns the library lacks are not shown, and estimates are not a location basis.","ip.crossManual":"Single source (local offline library)","ov.cardRtc":"List the candidates the browser actually produced in this run and compare them with the address seen for this connection.","ov.cardLink":"Open the check","rtc.explainTitle":"Browser-exposed addresses: self-check guide","rtc.explain1":"When setting up a peer-to-peer connection, a browser gathers local candidate addresses to negotiate a path. This page lists only the candidates actually produced in this run.","rtc.explain2":"Modern browsers usually replace private addresses with temporary names. Whether a concrete address appears depends on the browser policy and settings. A private LAN address is not the main risk measured here.","rtc.explain3":"The check relies on srflx public reflexive addresses and host public addresses: 10/8, 172.16/12, 192.168/16, fc00::/7 and .local temporary names are removed first, then IPv4 and IPv6 are compared with their own connection exits. This site does not collect or upload those addresses.","rtc.explain4":"Several public STUN endpoints are probed concurrently to obtain a public reflexive address. The result describes this connection and this path at this moment only.","rtc.compareTitle":"Address seen for this connection","rtc.match":"No WebRTC leak detected in this run.","rtc.noPublic":"No comparable public address was obtained in this run, so whether a leak occurred cannot be determined; this does not mean no leak.","rtc.scope":"The result describes this connection, this browser and this path only; relay (TURN relay) is displayed for reference and never takes part in the decision.","ov.cardIp":"See the public IP of this connection and its public attribution details.","rtc.col.compare":"Vs. connection","rtc.col.category":"IP source class","rtc.swipeHint":"← Swipe left / right to see the full table →","rtc.cat.hostPrivate":"host (private local)","rtc.cat.hostPublic":"host (local public)","rtc.cat.srflx":"srflx (STUN public reflexive)","rtc.cat.relay":"relay (TURN relay)","rtc.cat.prflx":"prflx (peer reflexive — not used)","rtc.cat.other":"other (not used)","rtc.cmp.notUsed":"Not used in decision","rtc.cmp.noPeer":"No same-version exit","rtc.verdict.okTitle":"No WebRTC leak detected","rtc.verdict.okNote":"The public candidates received in this run match the connection exit; this applies to this path and this run only.","rtc.verdict.okSup":"The table below still lists every candidate so you can verify it yourself; results may differ on another network or browser.","rtc.verdict.leakTitle":"WebRTC leak detected","rtc.verdict.leakNote":"This run detected {n} public address(es) different from the page exit: the browser exposed another public address instead of using the current exit. That is a WebRTC leak. The table marks them (srflx = public address seen by STUN; host = local public address).","rtc.verdict.leakSup":"The table below lists every candidate from this run for you to review; whether to change network settings is up to you.","rtc.verdict.grayTitle":"Cannot determine whether a leak occurred in this run","rtc.verdict.grayNote":"No comparable address was received in this run, so this run can neither confirm a leak nor rule one out. This does not mean no leak. It commonly happens when the current network or browser takes over the whole UDP probe path; this page does not guess the cause. You can run once in a different network state, then re-test in the current state.","rtc.verdict.noPublicTitle":"Cannot determine whether a leak occurred in this run","rtc.verdict.noPublicNote":"Only private addresses, temporary names or relay addresses were received, or the same-version connection exit is missing, so no comparable public address was available. This does not mean no leak, and it does not confirm a leak either. The table below still lists every candidate.","rtc.verdict.unsupportedTitle":"Candidate gathering is unavailable in this browser","rtc.verdict.unsupportedNote":"No candidate could be listed in this run, so whether a leak occurred cannot be determined; this is unrelated to \"no leak\".","rtc.verdict.baselineHit":"Compared with the previous run: {n} previously recorded public address(es) reappeared. Read this together with the comparison above.","rtc.verdict.baselineMiss":"Compared with the previous run: none of the previously recorded public addresses reappeared. If this run had zero candidates, it is still undetermined.","rtc.verdict.disclaimer":"Note: this check reflects only the candidates the browser actually handed over in this run and is affected by browser policy and current network configuration. When no comparable public address is available, the run is always reported as \"Cannot determine whether a leak occurred\"; no absolute accuracy is claimed. IPv4 and IPv6 are compared independently.","rtc.internalRiskNote":"This check compares the public addresses the browser exposes with the page exit: if they differ, a WebRTC leak has occurred. Run once over a direct connection, then re-test in your current network state — this page compares against the previous run automatically.","rtc.netLegendTitle":"Address classes","rtc.legendLine":"Public IP {pub} · Private LAN IP {priv} · Other {other}","rtc.badgePublic":"Public IP","rtc.badgePrivate":"Private LAN IP","rtc.stateOk":"OK","rtc.stateBad":"Error","rtc.verdict.exitLine":"Connection exit for this run: IPv4 {v4} · IPv6 {v6}","rtc.cmp.same":"Match","rtc.cmp.diff":"Differs","rtc.cmp.na":"N/A","rtc.cmp.pending":"Connection address unavailable","rtc.alias":"browser temporary name","rtc.metaStun":"STUN endpoint groups that returned a public reflexive address: {a}/{t}","rtc.metaLine":"{n} unique candidates · {ms} ms · {state}","rtc.metaComplete":"gathering complete","rtc.metaTimeout":"time limit reached; results may be incomplete","rtc.metaUnsupported":"unsupported by browser"};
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
window.IPCK_PAGE = {"lang":"en","structure":"overview","mode":"overview","version":"v50-r3","policyVersion":"2026-11-14.2","contact":"akk@dds.lxi.be","publicMode":true,"features":{"ip":true,"arbitraryIp":true,"webrtc":true},"lib":{"provider":"DB-IP Lite (City-Lite + ASN-Lite)","license":"CC BY 4.0","attribution":"IP Geolocation by DB-IP","attributionUrl":"https://db-ip.com/","version":null,"buildMonth":null,"fetchedAt":null,"sourceUrl":null,"checksum":null,"rowCount":0,"ipv6RowCount":0,"shardCount":null,"ipv6ShardCount":null,"ipv6":false,"status":"not-loaded","from":"inline","mode":"inline"}};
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

