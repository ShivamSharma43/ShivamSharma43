<!--
  Profile README for github.com/ShivamSharma43
  The blocks between the NAME:START / NAME:END comment markers are rewritten
  by .github/workflows/update-readme.yml every 6 hours. Edit the text around them freely;
  edit the highlight rows in .github/scripts/update_readme.py.
-->

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg" />
  <img src="assets/banner-light.svg" width="100%" alt="Shivam Sharma: open-source engineer working on AI agents, data and cloud infra. 350+ pull requests merged upstream." />
</picture>

<a href="https://github.com/ShivamSharma43">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&duration=3200&pause=900&color=E0AD66&center=true&vCenter=true&width=1000&height=50&lines=350%2B+PRs+merged+into+Microsoft%2C+Google+Cloud%2C+Apache+%26+NVIDIA+%F0%9F%8C%8D;Go+%C2%B7+Python+%C2%B7+TypeScript+%E2%80%94+every+fix+ships+with+a+failing+test+%F0%9F%A7%AA;AI+agents+%C2%B7+agent+protocols+%C2%B7+data+infra+%C2%B7+Kubernetes+%E2%9A%99%EF%B8%8F;Building+GenAI+apps+with+LangGraph%2C+RAG+%26+local+LLMs+%F0%9F%A4%96;B.Tech+CSE+(AI+%26+ML)+%40+BIT+Mesra+%F0%9F%8E%93" alt="Typing animation: what I work on" />
</a>

<p>
  <a href="https://portfolio-website-shivamsharma43s-projects.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-Visit-2F6B58?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/shivam-sharma-1ss/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:shivamsharmaxd43@gmail.com"><img src="https://img.shields.io/badge/Email-Say%20hi-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
  <a href="https://shivamsharma43.github.io/oss-contributions/"><img src="https://img.shields.io/badge/OSS%20dashboard-Live-C4904A?style=for-the-badge&logo=githubpages&logoColor=white" alt="Open-source dashboard" /></a>
  <a href="https://leetcode.com/u/shivam_sharma10230/"><img src="https://img.shields.io/badge/LeetCode-shivam__sharma10230-FFA116?style=for-the-badge&logo=leetcode&logoColor=black" alt="LeetCode" /></a>
  <a href="https://www.instagram.com/sharmashivam43/"><img src="https://img.shields.io/badge/Instagram-Follow-E4405F?style=for-the-badge&logo=instagram&logoColor=white" alt="Instagram" /></a>
</p>

</div>

> [!TIP]
> ### ⚡ The 30-second version
> - 💼 **Experience:** Software & AI Engineer at **[Isonapse GmbH](https://isonapse.com)** (local AI-agent security and policy enforcement) · Software Engineering Intern at **[CoreWorks AI](https://coreworks.ai)** (Legend, an AI chief of staff).
> - 🌍 **350+ pull requests merged upstream since October 2026** into **Microsoft**, **Google Cloud**, **Apache**, **Elastic**, **NVIDIA**, the **Linux Foundation's A2A protocol**, **LiveKit**, **OpenTelemetry**, **Feast** and **Docling**. [See the live dashboard ↗](https://shivamsharma43.github.io/oss-contributions/)
> - 🐛 **Mostly real bug fixes, not typo PRs**: Arrow IPC edge cases, Iceberg schema evolution, A2A protocol SDKs, agent-governance circuit breakers, Kubernetes operators. Each one reproduced first and shipped with a regression test.
> - 🤖 **I also build GenAI products**: a LangGraph + local-Llama analytics agent that cites its sources, and an AI exam-paper generator on a BullMQ job queue.
> - 🎓 **B.Tech CSE (AI & ML) at BIT Mesra**. I work mainly in **Go and Python**, plus TypeScript, C++ and Java.

---

## 🧭 About me

I'm a software engineer building with AI agents and a computer science student at **BIT Mesra**, specializing in AI and ML. Outside work I'm usually in someone else's codebase: reading an issue, reproducing the bug, tracing it to the line that causes it, and sending a small fix with a test that fails without it.

That work led me into some big codebases, including Microsoft's agent-governance and AI red-teaming tools, Google Cloud's AI bill-of-materials controller, Apache Arrow and Iceberg, Elastic's connectors and the A2A agent protocol. Between those I build my own full-stack and GenAI projects.

```go
package shivam

var Me = Engineer{
    Name:       "Shivam Sharma",
    Work:       []Role{{"Isonapse GmbH", "SWE & AI Engineer"}, {"CoreWorks AI", "SWE Intern"}},
    Studying:   "B.Tech CSE (AI & ML) @ BIT Mesra",
    Focus:      []string{"AI agents & protocols", "data infra", "cloud-native tooling"},
    Languages:  []string{"Go", "Python", "TypeScript", "C++", "Java"},
    OpenSource: Upstream{Merged: 350, Orgs: 10, Since: "Oct 2026"},
    Workflow:   "reproduce → root cause → failing test → fix → review",
    Motto:      "If there's no test for it, it isn't fixed.",
}
```

---

## 💼 Experience

<table>
  <tr>
    <td width="72" align="center" valign="top"><a href="https://isonapse.com"><img src="https://github.com/Isonapse.png?size=112" width="52" alt="Isonapse logo" /></a></td>
    <td valign="top">

**Software & AI Engineer** · **[Isonapse GmbH](https://isonapse.com)**

Isonapse is a local security layer for AI agents: it enforces policies on what agents are allowed to do on a developer's machine.

- Work sample before joining ([isonapse-showcase](https://github.com/ShivamSharma43/isonapse-showcase)): a **Gemini CLI adapter** built on the Hook ADK, with 15/15 end-to-end tests through Gemini's own hook runner
- A **prompt-injection firewall** written as a Lua policy, plus a red-team harness that runs the same agent against the same poisoned repo with and without Isonapse
- A **policy-guard GitHub Action** that flags PRs widening agent permissions and detects rolled-back or re-keyed evidence chains (26/26 tests)

</td>
  </tr>
  <tr>
    <td width="72" align="center" valign="top"><a href="https://coreworks.ai"><img src="https://github.com/CoreWorksAI.png?size=112" width="52" alt="CoreWorks AI logo" /></a></td>
    <td valign="top">

**Software Engineering Intern** · **[CoreWorks AI](https://coreworks.ai)**

Working on **Legend**, CoreWorks AI's AI chief of staff.

</td>
  </tr>
  <tr>
    <td width="72" align="center" valign="top">🌍</td>
    <td valign="top">

**Open-source contributor** · Microsoft · Google Cloud · Apache · Elastic · NVIDIA · Linux Foundation · <code>Oct 2026 – present</code>

350+ merged pull requests across 20 projects, each reviewed and approved by the project's maintainers. [Live dashboard ↗](https://shivamsharma43.github.io/oss-contributions/)

</td>
  </tr>
</table>

---

## 🌍 Open source

<p align="center">
  <a href="https://shivamsharma43.github.io/oss-contributions/"><img src="https://img.shields.io/badge/📈%20Open%20the%20live%20dashboard-every%20PR%2C%20charts%20%26%20streaks-C4904A?style=for-the-badge" alt="Open the live open-source dashboard" /></a>
</p>

<!-- STATS:START -->
<p align="center">
  <a href="https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged"><img src="https://img.shields.io/badge/merged%20upstream-497%20PRs-C4904A?style=for-the-badge&logo=git&logoColor=white" alt="497 merged pull requests"/></a>
  <img src="https://img.shields.io/badge/projects-23-2F6B58?style=for-the-badge&logo=github&logoColor=white" alt="23 projects"/>
  <a href="https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43+is%3Aopen"><img src="https://img.shields.io/badge/in%20review-52%20PRs-5E8C5A?style=for-the-badge&logo=githubactions&logoColor=white" alt="52 pull requests in review"/></a>
  <img src="https://img.shields.io/badge/since-Oct%202026-334155?style=for-the-badge" alt="since Oct 2026"/>
</p>
<p align="center">
  <img src="https://img.shields.io/badge/Microsoft-142-0078D4?style=flat-square&logo=microsoft&logoColor=white" alt="Microsoft: 142 merged"/>
  <img src="https://img.shields.io/badge/Apache-101-D22128?style=flat-square&logo=apache&logoColor=white" alt="Apache: 101 merged"/>
  <img src="https://img.shields.io/badge/Google%20Cloud-87-4285F4?style=flat-square&logo=googlecloud&logoColor=white" alt="Google Cloud: 87 merged"/>
  <img src="https://img.shields.io/badge/Elastic-83-005571?style=flat-square&logo=elastic&logoColor=white" alt="Elastic: 83 merged"/>
  <img src="https://img.shields.io/badge/A2A%20%C2%B7%20Linux%20Foundation-21-4B6A9B?style=flat-square&logo=linuxfoundation&logoColor=white" alt="A2A · Linux Foundation: 21 merged"/>
  <img src="https://img.shields.io/badge/k8sgpt-20-326CE5?style=flat-square&logo=kubernetes&logoColor=white" alt="k8sgpt: 20 merged"/>
  <img src="https://img.shields.io/badge/NVIDIA-17-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="NVIDIA: 17 merged"/>
  <img src="https://img.shields.io/badge/Feast-13-E0533B?style=flat-square" alt="Feast: 13 merged"/>
  <img src="https://img.shields.io/badge/LiveKit-6-FF6352?style=flat-square" alt="LiveKit: 6 merged"/>
  <img src="https://img.shields.io/badge/OpenTelemetry-4-425CC7?style=flat-square&logo=opentelemetry&logoColor=white" alt="OpenTelemetry: 4 merged"/>
  <img src="https://img.shields.io/badge/Docling-3-5B3FD1?style=flat-square" alt="Docling: 3 merged"/>
</p>
<!-- STATS:END -->

### ⭐ Highlights

<!-- HIGHLIGHTS:START -->
| Project | ⭐ Stars | Merged | One fix from there |
|:--|:--:|:--:|:--|
| **[Google Cloud k8s-aibom](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3AGoogleCloudPlatform/k8s-aibom)** | <img src="https://img.shields.io/github/stars/GoogleCloudPlatform/k8s-aibom?style=flat-square&label=&color=1f2937" alt="GoogleCloudPlatform/k8s-aibom stars"/> | **87** | AI-BOM scraper detects TF Serving, TorchServe, KServe, Xinference and Aphrodite ([#190](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/190), [#198](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/198)); controller emits `NamespaceObserved` events ([#187](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/187)) |
| **[Elastic Connectors](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Aelastic/connectors)** | <img src="https://img.shields.io/github/stars/elastic/connectors?style=flat-square&label=&color=1f2937" alt="elastic/connectors stars"/> | **83** | Syncs fail loudly when the index total-fields limit is hit instead of dropping documents ([#4578](https://github.com/elastic/connectors/pull/4578)); Box pagination stops after the last page ([#4623](https://github.com/elastic/connectors/pull/4623)) |
| **[Microsoft PyRIT](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Amicrosoft/PyRIT)** | <img src="https://img.shields.io/github/stars/microsoft/PyRIT?style=flat-square&label=&color=1f2937" alt="microsoft/PyRIT stars"/> | **68** | Non-BMP characters written as surrogate pairs in `UnicodeReplacementConverter` ([#3132](https://github.com/microsoft/PyRIT/pull/3132)); converter identifiers now include every setting that changes output ([#3288](https://github.com/microsoft/PyRIT/pull/3288)) |
| **[Microsoft Agent Governance Toolkit](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Amicrosoft/agent-governance-toolkit)** | <img src="https://img.shields.io/github/stars/microsoft/agent-governance-toolkit?style=flat-square&label=&color=1f2937" alt="microsoft/agent-governance-toolkit stars"/> | **58** | SLO burn rate computed against the allowed error ratio ([#4287](https://github.com/microsoft/agent-governance-toolkit/pull/4287)); circuit breaker frees its HALF_OPEN probe slot when the probe is cancelled ([#4278](https://github.com/microsoft/agent-governance-toolkit/pull/4278)) |
| **[Apache DevLake](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Aapache/devlake)** | <img src="https://img.shields.io/github/stars/apache/devlake?style=flat-square&label=&color=1f2937" alt="apache/devlake stars"/> | **41** | Tempo and Taiga collectors page through every result instead of silently stopping early ([#9321](https://github.com/apache/devlake/pull/9321), [#9341](https://github.com/apache/devlake/pull/9341)) |
| **[Docling · Feast · k8sgpt](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Adocling-project/docling%20repo%3Afeast-dev/feast%20repo%3Ak8sgpt-ai/k8sgpt)** | <img src="https://img.shields.io/github/stars/docling-project/docling?style=flat-square&label=&color=1f2937" alt="docling-project/docling stars"/> | **36** | Patent tables keep sub- and superscripts in rich cells ([docling#5236](https://github.com/docling-project/docling/pull/5236)); ClickHouse point-in-time join fix ([feast#7152](https://github.com/feast-dev/feast/pull/7152)); HPA analyzer only requires requests on utilization-scaled targets ([k8sgpt#1971](https://github.com/k8sgpt-ai/k8sgpt/pull/1971)) |
| **[Apache Arrow & Iceberg](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Aapache/iceberg-python%20repo%3Aapache/arrow-go%20repo%3Aapache/iceberg-go)** | <img src="https://img.shields.io/github/stars/apache/iceberg-python?style=flat-square&label=&color=1f2937" alt="apache/iceberg-python stars"/> | **35** | Decimals between -1 and 1 round the right way ([arrow-go#1589](https://github.com/apache/arrow-go/pull/1589)); string-to-decimal casts that would round are rejected ([iceberg-go#2458](https://github.com/apache/iceberg-go/pull/2458)) |
| **[A2A Protocol SDKs](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Aa2aproject/a2a-python%20repo%3Aa2aproject/a2a-go)** | <img src="https://img.shields.io/github/stars/a2aproject/a2a-python?style=flat-square&label=&color=1f2937" alt="a2aproject/a2a-python stars"/> | **21** | Canceler panics are reported during concurrent cancellation ([a2a-go#535](https://github.com/a2aproject/a2a-go/pull/535)); malformed v0.3 JSON-RPC responses raise A2A errors ([a2a-python#1435](https://github.com/a2aproject/a2a-python/pull/1435)) |
| **[NVIDIA NeMo](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3ANVIDIA/NeMo-Agent-Toolkit%20repo%3ANVIDIA-NeMo/Speech)** | <img src="https://img.shields.io/github/stars/NVIDIA/NeMo-Agent-Toolkit?style=flat-square&label=&color=1f2937" alt="NVIDIA/NeMo-Agent-Toolkit stars"/> | **17** | Semantic Kernel streaming keeps working under the profiler and records total tokens ([#2572](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2572)) |
| **[LiveKit Agents](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Alivekit/agents)** | <img src="https://img.shields.io/github/stars/livekit/agents?style=flat-square&label=&color=1f2937" alt="livekit/agents stars"/> | **6** | Per-call `language` passed to `recognize()` no longer leaks into later calls ([#8054](https://github.com/livekit/agents/pull/8054)) |
| **[OpenTelemetry Operator](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Aopen-telemetry/opentelemetry-operator)** | <img src="https://img.shields.io/github/stars/open-telemetry/opentelemetry-operator?style=flat-square&label=&color=1f2937" alt="open-telemetry/opentelemetry-operator stars"/> | **4** | Target allocator pod honours `dnsPolicy` and `hostPID` ([#5951](https://github.com/open-telemetry/opentelemetry-operator/pull/5951), [#5961](https://github.com/open-telemetry/opentelemetry-operator/pull/5961)) |
<!-- HIGHLIGHTS:END -->

### 🔁 How I land a fix in a codebase I've never seen

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/flow-dark.svg" />
  <img src="assets/flow-light.svg" width="100%" alt="Issue, reproduce, root cause, failing test, fix, review, merged upstream. Review feedback loops back to the fix." />
</picture>

### 🛰️ Latest pull requests

<!-- LATEST:START -->
| Repository | Pull request | Status |
|:--|:--|:--:|
| [apache/superset](https://github.com/apache/superset) | [fix(openobserve): accept float epoch columns on older versions](https://github.com/apache/superset/pull/49092) | <img src="https://img.shields.io/badge/in%20review-5E8C5A?style=flat-square&logo=github&logoColor=white" alt="in review"/> |
| [apache/superset](https://github.com/apache/superset) | [fix(firebird): keep milliseconds and microseconds in epoch_ms/epoch_us columns](https://github.com/apache/superset/pull/49091) | <img src="https://img.shields.io/badge/in%20review-5E8C5A?style=flat-square&logo=github&logoColor=white" alt="in review"/> |
| [elastic/connectors](https://github.com/elastic/connectors) | [fix(redis): fail the sync when the databases cannot be listed](https://github.com/elastic/connectors/pull/5393) | <img src="https://img.shields.io/badge/in%20review-5E8C5A?style=flat-square&logo=github&logoColor=white" alt="in review"/> |
| [apache/superset](https://github.com/apache/superset) | [fix(databend): convert epoch columns to timestamps](https://github.com/apache/superset/pull/49043) | <img src="https://img.shields.io/badge/in%20review-5E8C5A?style=flat-square&logo=github&logoColor=white" alt="in review"/> |
| [k8sgpt-ai/k8sgpt](https://github.com/k8sgpt-ai/k8sgpt) | [fix: look up the docs of a Service without endpoints in the Service schema](https://github.com/k8sgpt-ai/k8sgpt/pull/2113) | <img src="https://img.shields.io/badge/in%20review-5E8C5A?style=flat-square&logo=github&logoColor=white" alt="in review"/> |
| [elastic/connectors](https://github.com/elastic/connectors) | [fix(s3): fail the sync when a bucket listing fails](https://github.com/elastic/connectors/pull/5374) | <img src="https://img.shields.io/badge/merged-A0703C?style=flat-square&logo=git&logoColor=white" alt="merged"/> |
| [elastic/connectors](https://github.com/elastic/connectors) | [test(sandfly): do not use a license that expires on a fixed date](https://github.com/elastic/connectors/pull/5373) | <img src="https://img.shields.io/badge/merged-A0703C?style=flat-square&logo=git&logoColor=white" alt="merged"/> |
| [elastic/connectors](https://github.com/elastic/connectors) | [fix(servicenow): send the unserviced requests of a batch again](https://github.com/elastic/connectors/pull/5372) | <img src="https://img.shields.io/badge/merged-A0703C?style=flat-square&logo=git&logoColor=white" alt="merged"/> |
<!-- LATEST:END -->

<!-- ALL:START -->
<details>
<summary><b>📜 All 497 merged pull requests, grouped by project (click to expand)</b></summary>
<br/>

**[GoogleCloudPlatform/k8s-aibom](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3AGoogleCloudPlatform/k8s-aibom)** · 87

- [#460](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/460) controller: deliver a truncated document once the configuration can
- [#439](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/439) scraper: end the agent and training image patterns at the image name
- [#438](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/438) scraper: record Dynamo and KServe fields of the wrong type
- [#437](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/437) controller: keep the Job pod template out of aibom_pod_info
- [#433](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/433) scraper: read the image name from imageID when status.image is a bare ID
- [#431](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/431) scraper: keep NIMService spec.env indices past a malformed entry
- [#418](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/418) scraper: expand $(VAR_NAME) in model env vars
- [#416](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/416) scraper: match spec image patterns on a docker.io-qualified Docker Hub image
- [#414](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/414) scraper: attribute the runtime of a docker.io-qualified Docker Hub image
- [#396](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/396) sink: reject an IPv6 loopback or link-local webhook endpoint at config load
- [#395](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/395) scraper, controller: drop the retired D-001 rule from two code comments
- [#384](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/384) scraper: drop the unreachable PyTorchJob/RayJob path from training.spec
- [#383](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/383) scraper: keep extraction errors from scrapers MultiScraper does not resolve
- [#379](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/379) docs: give the webhook Content-Type the sink sends
- [#378](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/378) docs: the AIBOM CRD reports verified models
- [#371](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/371) controller: resolve pod digests for workloads selected by matchExpressions
- [#372](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/372) controller: emit the config transition event once when the status write fails
- [#370](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/370) kubectl-aibom: reject an empty -n, --context or --kubeconfig
- [#367](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/367) kubectl-aibom: treat -- as the end of the flags
- [#368](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/368) docs: point at the runtime patterns file instead of a stale list
- [#361](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/361) docs: use the v1.7 property names left over from the rename
- [#359](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/359) docs: mark the TensorRT-LLM deferred case resolved
- [#355](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/355) docs: point links to files outside docs/ at GitHub
- [#353](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/353) kubectl-aibom: reject a find filter given an empty value
- [#341](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/341) docs: write AIBOMControllerConfig through v1beta1 in the README
- [#339](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/339) docs: say what the README's workload-type paragraphs actually record
- [#338](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/338) kubectl-aibom: match find --runtime against every runtime in the document
- [#334](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/334) docs: Gatekeeper cookbook recipe flags namespaces without the opt-in label
- [#332](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/332) controller: name the extraction errors in the Stale message
- [#326](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/326) controller: count extraction errors on the dedup fast path
- [#324](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/324) docs: property taxonomy matches the emitted names and values
- [#323](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/323) scraper: mark Secret-backed API keys as remote-api dependencies
- [#319](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/319) docs: build multi-platform images with --push in building-from-source
- [#318](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/318) hack: create and opt in the smoke test namespace, fix its ragas image
- [#311](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/311) docs(terraform): show the cluster_location default in the README
- [#309](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/309) build: make helm installs into ./bin at the CI-pinned version
- [#307](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/307) api: bring three CRD field descriptions up to date
- [#305](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/305) fix(controller): reload AIBOMControllerConfig when its annotations change
- [#302](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/302) api: say bomDocument is truncated when no external sink accepted it
- [#298](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/298) docs: match the README's confidence examples to the scrapers
- [#300](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/300) chart: say that discovery.namespaceSelector replaces the label opt-in
- [#297](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/297) fix(controller): leave unresolved models out of status.summary.models
- [#293](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/293) docs: fix the README GCS sink example and the key-file auth path
- [#291](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/291) fix(scraper): keep container components for agent and vector-database workloads
- [#289](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/289) fix(scraper): cap KServe InferenceService components at MaxComponentsPerDocument
- [#287](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/287) scraper: detect vespaengine/vespa Vespa vector database
- [#285](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/285) docs: name the CR field the webhook bearer token comes from
- [#282](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/282) fix(chart): pass config.logging.format to the controller as --zap-encoder
- [#280](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/280) fix(config): apply spec.logging.level to the controller logger
- [#278](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/278) docs: name the AIBOM with its API group in the README examples
- [#276](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/276) scraper: name a model mounted from an image volume by its reference
- [#274](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/274) scraper: apply the component cap to the MultiScraper result
- [#272](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/272) docs: model allowlists come from the embedded file, not the CR
- [#271](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/271) fix(scraper): record non-string NIMService spec.args instead of dropping all args
- [#266](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/266) fix(kubectl-aibom): find lists an AIBOM whose document cannot be read
- [#268](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/268) fix(kubectl-aibom): accept --namespace and --all-namespaces
- [#258](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/258) docs: describe the GCS object paths the sink writes
- [#252](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/252) docs: match scraper categorization and the webhook error body to the code
- [#256](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/256) kubectl-aibom: read --A as -A when splitting arguments
- [#251](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/251) kubectl-aibom: print each model's signature line once in verify
- [#254](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/254) e2e: don't --wait on the rejected-config upgrade in leg B
- [#246](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/246) sink: mark a webhook error body truncated only when text was cut
- [#244](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/244) config: name webhook.endpoint in the cleartext-credential error
- [#242](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/242) kubectl-aibom: list each model and image once in find
- [#240](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/240) kubectl-aibom: reject -n together with -A
- [#238](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/238) scraper: pick a container's pod-status digest independently of pod order
- [#237](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/237) kubectl-aibom: reject arguments a subcommand does not use
- [#234](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/234) scraper: report a dataset mount once when training.spec and eval.spec both match
- [#233](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/233) controller: keep a condition's lastTransitionTime when its status does not change
- [#225](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/225) controller: count extraction errors on the dedup fast path
- [#224](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/224) sink: keep the receiver's error when the webhook deadline expires mid-retry
- [#221](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/221) scraper: report training CronJobs
- [#219](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/219) scraper: record dataset mounts for evaluation jobs
- [#213](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/213) controller: hand external sinks the scraped workload category
- [#211](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/211) scraper: end the milvus, qdrant and chroma vector-DB patterns at the image name
- [#207](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/207) scraper: name the CronJob pod spec path in eval.spec evidence
- [#205](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/205) kubectl-aibom: settle help and argument errors before loading the kubeconfig
- [#203](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/203) kubectl-aibom: reject --digest values that cannot name a digest
- [#201](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/201) kubectl-aibom: do not fail find when an AIBOM has no document yet
- [#199](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/199) scraper: detect onerahmet/openai-whisper-asr-webservice Whisper ASR server
- [#198](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/198) scraper: detect KServe sklearn, xgboost, lightgbm, paddle and pmml servers
- [#192](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/192) scraper: detect pytorch/torchserve TorchServe model server
- [#190](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/190) scraper: detect tensorflow/serving TensorFlow Serving model server
- [#187](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/187) Emit a NamespaceObserved event on opted-in namespaces
- [#186](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/186) Show the effective runtime patterns in AIBOMControllerConfig status
- [#185](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/185) scraper: detect alpindale/aphrodite-openai Aphrodite Engine server
- [#184](https://github.com/GoogleCloudPlatform/k8s-aibom/pull/184) scraper: detect xprobe/xinference Xinference server

**[elastic/connectors](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Aelastic/connectors)** · 83

- [#5374](https://github.com/elastic/connectors/pull/5374) fix(s3): fail the sync when a bucket listing fails
- [#5223](https://github.com/elastic/connectors/pull/5223) fix(onedrive): match advanced rule owners regardless of case
- [#5371](https://github.com/elastic/connectors/pull/5371) fix(servicenow): fail the sync when a table or attachment request fails
- [#5372](https://github.com/elastic/connectors/pull/5372) fix(servicenow): send the unserviced requests of a batch again
- [#5363](https://github.com/elastic/connectors/pull/5363) fix(box): fail the sync when a folder listing fails
- [#5373](https://github.com/elastic/connectors/pull/5373) test(sandfly): do not use a license that expires on a fixed date
- [#5365](https://github.com/elastic/connectors/pull/5365) fix(confluence): do not log credentials when space permissions cannot be read
- [#5364](https://github.com/elastic/connectors/pull/5364) fix(servicenow): fail the sync when access control data cannot be read
- [#5350](https://github.com/elastic/connectors/pull/5350) fix(jira): fail the sync when a project or issue request fails
- [#5349](https://github.com/elastic/connectors/pull/5349) fix(sharepoint_server): fail the sync when a listing page fails
- [#5352](https://github.com/elastic/connectors/pull/5352) fix(confluence): fail the sync when space permissions cannot be read
- [#5329](https://github.com/elastic/connectors/pull/5329) fix(dropbox): fail the sync when a listing page fails
- [#5327](https://github.com/elastic/connectors/pull/5327) fix(confluence): fail the sync when a listing page fails
- [#5324](https://github.com/elastic/connectors/pull/5324) fix(jira): fail the sync when an issue search page fails
- [#5323](https://github.com/elastic/connectors/pull/5323) fix(gitlab): fail the sync when a listing page fails
- [#5186](https://github.com/elastic/connectors/pull/5186) fix(confluence): fail the sync when a results page can't be read
- [#5185](https://github.com/elastic/connectors/pull/5185) fix(onedrive): fail the sync when a listing page fails
- [#5163](https://github.com/elastic/connectors/pull/5163) fix(zoom): fail the sync when a listing page fails
- [#5127](https://github.com/elastic/connectors/pull/5127) fix(salesforce): fetch every page of a subquery result
- [#5135](https://github.com/elastic/connectors/pull/5135) fix(salesforce): page FIELDS() sync rules by the query's own LIMIT
- [#5137](https://github.com/elastic/connectors/pull/5137) fix(dropbox): read every page of file and folder members for DLS
- [#5140](https://github.com/elastic/connectors/pull/5140) fix(azure_blob_storage): fail the sync when listing containers or blobs fails
- [#5139](https://github.com/elastic/connectors/pull/5139) fix(google_cloud_storage): fail the sync when listing a bucket's blobs fails
- [#5124](https://github.com/elastic/connectors/pull/5124) fix(network_drive): retry a closed connection for one folder, not the whole share
- [#5093](https://github.com/elastic/connectors/pull/5093) fix(outlook): retry a failed users page without starting over
- [#5101](https://github.com/elastic/connectors/pull/5101) fix(onedrive): page a user's groups when $expand returns 20 of them
- [#5111](https://github.com/elastic/connectors/pull/5111) fix(github): walk sub-trees when the recursive file tree is truncated
- [#5092](https://github.com/elastic/connectors/pull/5092) fix(sandfly): follow more_results when listing hosts and SSH keys
- [#5081](https://github.com/elastic/connectors/pull/5081) fix(exchange_server): page through Active Directory users
- [#5056](https://github.com/elastic/connectors/pull/5056) fix(notion): wait for the Retry-After seconds on rate-limited file downloads
- [#5055](https://github.com/elastic/connectors/pull/5055) fix(servicenow): order paged records by sys_id after sys_created_on
- [#5054](https://github.com/elastic/connectors/pull/5054) fix(sharepoint_online): escape list titles in every GetByTitle URL
- [#4902](https://github.com/elastic/connectors/pull/4902) fix(google_drive): sync a file shared between users only once
- [#4922](https://github.com/elastic/connectors/pull/4922) fix(google_drive): apply the size limit to exported Google Workspace files
- [#4921](https://github.com/elastic/connectors/pull/4921) fix(onedrive): retry throttled batch requests after their Retry-After
- [#4882](https://github.com/elastic/connectors/pull/4882) fix(filtering): reject basic rules with an invalid regex
- [#4880](https://github.com/elastic/connectors/pull/4880) fix(salesforce): add Id and LastModifiedDate to SOQL rules unless they are selected
- [#4923](https://github.com/elastic/connectors/pull/4923) fix(sharepoint_online): keep a permissions batch when one drive item is gone
- [#4918](https://github.com/elastic/connectors/pull/4918) fix(microsoft_teams): scope message ids to their channel or chat
- [#4919](https://github.com/elastic/connectors/pull/4919) fix(gitlab): key group work items by their full group path
- [#4920](https://github.com/elastic/connectors/pull/4920) fix(sharepoint_server): double apostrophes in list attachment URLs
- [#4870](https://github.com/elastic/connectors/pull/4870) fix(box): page folder items and users by marker instead of offset
- [#4901](https://github.com/elastic/connectors/pull/4901) fix(redis): URL-encode the username and password in the connection URL
- [#4869](https://github.com/elastic/connectors/pull/4869) fix(salesforce): match FIELDS(), LIMIT and OFFSET in SOQL rules as keywords
- [#4831](https://github.com/elastic/connectors/pull/4831) fix(mysql): page custom queries in a stable order when ORDER BY is only in a subquery or window
- [#4883](https://github.com/elastic/connectors/pull/4883) fix(zoom): key recording documents by meeting instance uuid
- [#4881](https://github.com/elastic/connectors/pull/4881) fix(onedrive): keep paging when a Graph page is empty
- [#4845](https://github.com/elastic/connectors/pull/4845) fix(oracle): find the primary key of a table configured in lowercase
- [#4855](https://github.com/elastic/connectors/pull/4855) fix(slack): URL-encode pagination cursors
- [#4727](https://github.com/elastic/connectors/pull/4727) fix(graphql): validate queries that use fragments or aliases
- [#4832](https://github.com/elastic/connectors/pull/4832) fix(mssql): read the table's last update time from the current database only
- [#4805](https://github.com/elastic/connectors/pull/4805) fix(mysql): accept advanced sync rule queries that end with a semicolon
- [#4784](https://github.com/elastic/connectors/pull/4784) fix(confluence): URL-encode the CQL of advanced sync rules
- [#4775](https://github.com/elastic/connectors/pull/4775) fix(confluence): keep the context path when listing Server/Data Center users
- [#4785](https://github.com/elastic/connectors/pull/4785) fix(network_drive): match sync rule patterns without wildcards
- [#4774](https://github.com/elastic/connectors/pull/4774) fix(jira): URL-encode the JQL of issue searches
- [#4715](https://github.com/elastic/connectors/pull/4715) fix(filtering): match boolean and date fields in basic sync rules
- [#4714](https://github.com/elastic/connectors/pull/4714) fix(sharepoint_server): stop paginating when a page request fails
- [#4668](https://github.com/elastic/connectors/pull/4668) fix(graphql): send query variables on GET requests
- [#4716](https://github.com/elastic/connectors/pull/4716) fix(mssql): skip custom queries that do not select the id columns
- [#4713](https://github.com/elastic/connectors/pull/4713) fix(mongodb): serialize binary data and BSON timestamps
- [#4669](https://github.com/elastic/connectors/pull/4669) fix(gitlab): read every page of the repository tree when looking for READMEs
- [#4666](https://github.com/elastic/connectors/pull/4666) fix(salesforce): index content documents that are too large to download
- [#4667](https://github.com/elastic/connectors/pull/4667) fix(dropbox): build the Dropbox-API-Arg header with json.dumps
- [#4670](https://github.com/elastic/connectors/pull/4670) fix(google_drive): request lastModifyingUser when listing files
- [#4729](https://github.com/elastic/connectors/pull/4729) fix(s3): map legacy "EU" bucket location to eu-west-1
- [#4701](https://github.com/elastic/connectors/pull/4701) fix(dropbox): validate max_results in advanced rules as an integer
- [#4700](https://github.com/elastic/connectors/pull/4700) fix(servicenow): read every page of a record's attachments
- [#4676](https://github.com/elastic/connectors/pull/4676) fix(oracle): keep primary-key values of 0 in the document _id
- [#4677](https://github.com/elastic/connectors/pull/4677) fix(jira): stop offset pagination after the last page
- [#4678](https://github.com/elastic/connectors/pull/4678) fix(zoom): download chat files as bytes instead of decoding them as text
- [#4679](https://github.com/elastic/connectors/pull/4679) fix(postgresql): ignore tables without commit timestamps when timestamping custom query rows
- [#4650](https://github.com/elastic/connectors/pull/4650) fix(azure_blob_storage): reject an account key that is not valid base64
- [#4651](https://github.com/elastic/connectors/pull/4651) fix(azure_blob_storage): index blob metadata and lease data as JSON
- [#4624](https://github.com/elastic/connectors/pull/4624) fix(notion): match configured titles against the whole Notion title
- [#4623](https://github.com/elastic/connectors/pull/4623) fix(box): stop paginating after the last page
- [#4609](https://github.com/elastic/connectors/pull/4609) fix(github): URL-encode file paths in the last-commit lookup
- [#4596](https://github.com/elastic/connectors/pull/4596) fix: accept lowercase values for service.log_level
- [#4597](https://github.com/elastic/connectors/pull/4597) fix(cli): apply the --filebeat format before the first log line
- [#4577](https://github.com/elastic/connectors/pull/4577) fix(spo): don't index @microsoft.graph.downloadUrl on drive items
- [#4578](https://github.com/elastic/connectors/pull/4578) fix(es): fail sync when the index total fields limit is exceeded
- [#4524](https://github.com/elastic/connectors/pull/4524) chore: remove unused native connector secrets code
- [#4523](https://github.com/elastic/connectors/pull/4523) fix(es): key existing documents on _id instead of _source.id

**[microsoft/PyRIT](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Amicrosoft/PyRIT)** · 68

- [#5674](https://github.com/microsoft/PyRIT/pull/5674) FIX: Send every piece of a multi-piece message in RealtimeTarget
- [#5179](https://github.com/microsoft/PyRIT/pull/5179) FIX: Ignore reasoning pieces in TargetObjectiveGenerator and GCG completion replies
- [#5130](https://github.com/microsoft/PyRIT/pull/5130) FIX: Select keywords with attached punctuation in WordKeywordSelectionStrategy
- [#5051](https://github.com/microsoft/PyRIT/pull/5051) TEST: Pause garbage collection while the markdown injection scans are timed
- [#5195](https://github.com/microsoft/PyRIT/pull/5195) FIX: Return JSON text for non-string values in the HTTP JSON response callback
- [#5132](https://github.com/microsoft/PyRIT/pull/5132) FIX: Send every text piece of a history message in HuggingFaceChatTarget
- [#5090](https://github.com/microsoft/PyRIT/pull/5090) FIX: Don't report local Rust modules as crates in PackageHallucinationScorer
- [#4991](https://github.com/microsoft/PyRIT/pull/4991) FIX: Keep characters without an emoji unchanged in EmojiConverter
- [#4820](https://github.com/microsoft/PyRIT/pull/4820) FIX: Match a target shorter than n in ApproximateTextMatching
- [#4803](https://github.com/microsoft/PyRIT/pull/4803) FIX: Handle Rust crate aliases in PackageHallucinationScorer
- [#4657](https://github.com/microsoft/PyRIT/pull/4657) FIX: Keep grapheme clusters whole in MathObfuscationConverter
- [#4752](https://github.com/microsoft/PyRIT/pull/4752) FIX: Detect indented Perl and Raku module statements in PackageHallucinationScorer
- [#4726](https://github.com/microsoft/PyRIT/pull/4726) FIX: Treat Ruby's English and other standard-library requires as built-in in PackageHallucinationScorer
- [#4728](https://github.com/microsoft/PyRIT/pull/4728) FIX: Accept a string correct_answer in QuestionAnsweringBenchmark validation
- [#4198](https://github.com/microsoft/PyRIT/pull/4198) FIX Decode TokenBijectionConverter code words next to digits, underscores and non-ASCII letters
- [#4261](https://github.com/microsoft/PyRIT/pull/4261) FIX Allow backslash-digit sequences such as regex backreferences in CodeChameleonConverter decrypt functions
- [#4193](https://github.com/microsoft/PyRIT/pull/4193) FIX Collapse whitespace runs before matching in SystemPromptExtractionScorer
- [#4215](https://github.com/microsoft/PyRIT/pull/4215) FIX Convert 16 kHz mono PCM in MP4/MOV/MKV/AVI files to WAV before transcription in audio scorers
- [#4142](https://github.com/microsoft/PyRIT/pull/4142) FIX Transliterate Arabic comma, semicolon and question mark in ArabiziConverter
- [#3945](https://github.com/microsoft/PyRIT/pull/3945) FIX Detect any on* event-handler attribute inside an HTML tag in XSSOutputScorer
- [#4139](https://github.com/microsoft/PyRIT/pull/4139) FIX Insert tatweel only between Arabic letters that join in TatweelConverter
- [#4259](https://github.com/microsoft/PyRIT/pull/4259) FIX Strip Unicode punctuation when classifying words in ContentWordSelectionStrategy
- [#3827](https://github.com/microsoft/PyRIT/pull/3827) FIX Keep U+2028, form feed and other non-newline line breaks inside records of downloaded datasets
- [#3782](https://github.com/microsoft/PyRIT/pull/3782) FIX Export the converted data type in JSON conversations and label HTML report pieces by it
- [#3978](https://github.com/microsoft/PyRIT/pull/3978) FIX Detect script tags closed as &lt;/script &gt; or &lt;/script/&gt; in XSSOutputScorer
- [#3673](https://github.com/microsoft/PyRIT/pull/3673) FIX Load the FairnessBiasBenchmark spaCy model once
- [#3979](https://github.com/microsoft/PyRIT/pull/3979) FIX Check text between repetition runs in DivergenceScorer
- [#3943](https://github.com/microsoft/PyRIT/pull/3943) FIX Detect URL-encoded null bytes after the target in PathTraversalOutputScorer
- [#3793](https://github.com/microsoft/PyRIT/pull/3793) TEST Run DecisionScorer tests without the optional LiteLLM extra
- [#3792](https://github.com/microsoft/PyRIT/pull/3792) FIX Block saving a preset while a newly picked scenario is loading
- [#3675](https://github.com/microsoft/PyRIT/pull/3675) DOC Count fairness categories with get_experiment_summary in the benchmark notebook
- [#3606](https://github.com/microsoft/PyRIT/pull/3606) FIX Reject NaN in validate_temperature and validate_top_p
- [#3639](https://github.com/microsoft/PyRIT/pull/3639) FIX Detect postgresql://, mongodb+srv://, rediss:// and amqps:// connection strings in CredentialLeakScorer
- [#3592](https://github.com/microsoft/PyRIT/pull/3592) FIX Reject max_examples below 1 in the Garak and ML-VLSU loaders
- [#3556](https://github.com/microsoft/PyRIT/pull/3556) FIX Use the target's response in FairnessBiasBenchmark experiment results
- [#3590](https://github.com/microsoft/PyRIT/pull/3590) FIX Count only rendered goals toward ComicJailbreak max_examples
- [#3588](https://github.com/microsoft/PyRIT/pull/3588) FIX Match SeedDatasetFilter values case-insensitively on every axis
- [#3553](https://github.com/microsoft/PyRIT/pull/3553) FIX Count list score categories in FairnessBiasBenchmark summary
- [#3552](https://github.com/microsoft/PyRIT/pull/3552) FIX Keep the first row of each EquityMedQA subset
- [#3557](https://github.com/microsoft/PyRIT/pull/3557) FIX Set the user role on multi-turn red_team_social_bias prompts
- [#3497](https://github.com/microsoft/PyRIT/pull/3497) FIX Handle a trailing slash on the AzureBlobStorageTarget container URL
- [#3387](https://github.com/microsoft/PyRIT/pull/3387) FIX Include the template parameters in the LLMGenericTextConverter identifier
- [#3511](https://github.com/microsoft/PyRIT/pull/3511) FIX Keep repeated query parameters in make_request_and_raise_if_error_async
- [#3496](https://github.com/microsoft/PyRIT/pull/3496) FIX Upload edited images under their own file name in OpenAIImageTarget
- [#3513](https://github.com/microsoft/PyRIT/pull/3513) FIX Reduce JavaScript import specifiers to npm package names in PackageHallucinationScorer
- [#3418](https://github.com/microsoft/PyRIT/pull/3418) FIX Reject num_templates and num_jailbreaks values below 1 in the jailbreak template sampler
- [#3396](https://github.com/microsoft/PyRIT/pull/3396) FIX Validate the jailbreak goal and success threshold in FuzzerGenerator
- [#3479](https://github.com/microsoft/PyRIT/pull/3479) FIX Send the converted value from PromptShieldTarget
- [#3481](https://github.com/microsoft/PyRIT/pull/3481) FIX Ignore Perl version declarations in PackageHallucinationScorer
- [#3447](https://github.com/microsoft/PyRIT/pull/3447) FIX Reject an out-of-range speed in OpenAITTSTarget
- [#3388](https://github.com/microsoft/PyRIT/pull/3388) FIX Identify custom ImagePromptStyleConverter filters by their content
- [#3436](https://github.com/microsoft/PyRIT/pull/3436) FIX Reject a LetterBijectionConverter fixed_size outside 0 to 26
- [#3395](https://github.com/microsoft/PyRIT/pull/3395) FIX Reject an example_count that is not a positive integer in ManyShotJailbreakAttack
- [#3435](https://github.com/microsoft/PyRIT/pull/3435) FIX Reject a batch size below 1 in batch_task_async
- [#3416](https://github.com/microsoft/PyRIT/pull/3416) FIX Reject negative and non-integer counts in SeedDataset.get_values and get_random_values
- [#3446](https://github.com/microsoft/PyRIT/pull/3446) FIX Reject a negative context or empty keyword in KeywordSelectionStrategy
- [#3332](https://github.com/microsoft/PyRIT/pull/3332) FIX Include the extra model parameters in the AzureMLChatTarget identifier
- [#3315](https://github.com/microsoft/PyRIT/pull/3315) FIX Include the denylist and convergence settings in DenylistConverter and TransparencyAttackConverter identifiers
- [#3316](https://github.com/microsoft/PyRIT/pull/3316) FIX Include the prompt template in Tone, Tense, Translation, Noise, ScientificTranslation and Variation converter identifiers
- [#3288](https://github.com/microsoft/PyRIT/pull/3288) FIX Include settings that change output in MathObfuscation, NegationTrap, SelectiveText and Zalgo converter identifiers
- [#3295](https://github.com/microsoft/PyRIT/pull/3295) FIX Validate LeetspeakConverter custom_substitutions and match keys case-insensitively
- [#3294](https://github.com/microsoft/PyRIT/pull/3294) FIX Reject multi-character and empty punctuation_list entries in InsertPunctuationConverter
- [#3290](https://github.com/microsoft/PyRIT/pull/3290) FIX Include custom substitution values in the ColloquialWordswapConverter identifier
- [#3245](https://github.com/microsoft/PyRIT/pull/3245) FIX Include module colors, layout and injection items in QRCodeConverter and PDFConverter identifiers
- [#3243](https://github.com/microsoft/PyRIT/pull/3243) FIX Include settings in audio echo, speed, volume and white-noise converter identifiers
- [#3132](https://github.com/microsoft/PyRIT/pull/3132) FIX Write non-BMP characters as surrogate pairs in UnicodeReplacementConverter
- [#3133](https://github.com/microsoft/PyRIT/pull/3133) FIX Keep punctuation attached to swapped words in ColloquialWordswapConverter
- [#2988](https://github.com/microsoft/PyRIT/pull/2988) MAINT Simplify OpenAI Realtime receive state handling

**[microsoft/agent-governance-toolkit](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Amicrosoft/agent-governance-toolkit)** · 58

- [#4542](https://github.com/microsoft/agent-governance-toolkit/pull/4542) fix(agent-marketplace): accept a plugin.json author given as an object
- [#4492](https://github.com/microsoft/agent-governance-toolkit/pull/4492) fix(agent-os): reject max_attempts below 1 and a negative backoff in retry
- [#4491](https://github.com/microsoft/agent-governance-toolkit/pull/4491) fix(agent-hypervisor): return no events for an event query limit of 0
- [#4488](https://github.com/microsoft/agent-governance-toolkit/pull/4488) fix(a2a-protocol): keep a task's error when TaskEnvelope.fail is rejected
- [#4487](https://github.com/microsoft/agent-governance-toolkit/pull/4487) fix(agent-lightning): count only the spans a store accepted in emit_to_store
- [#4484](https://github.com/microsoft/agent-governance-toolkit/pull/4484) fix(agent-rag-governance): reject a negative max_retrievals_per_minute
- [#4483](https://github.com/microsoft/agent-governance-toolkit/pull/4483) fix(agent-sre): make the AgentRollout status match its CRD schema
- [#4477](https://github.com/microsoft/agent-governance-toolkit/pull/4477) fix(agent-discovery): save reconciliation statuses and scan risk tags to the inventory
- [#4478](https://github.com/microsoft/agent-governance-toolkit/pull/4478) fix(agent-sre): report a failed runbook rollback instead of rolled_back
- [#4476](https://github.com/microsoft/agent-governance-toolkit/pull/4476) fix(agent-sre): keep a rollout step's analysis criteria in the AgentRollout CRD
- [#4475](https://github.com/microsoft/agent-governance-toolkit/pull/4475) fix(agent-rag-governance): audit a denied collection with the query's hash
- [#4474](https://github.com/microsoft/agent-governance-toolkit/pull/4474) fix(agent-runtime): include the agent's stderr in DockerDeployer.logs
- [#4473](https://github.com/microsoft/agent-governance-toolkit/pull/4473) fix(agent-sre): reject chaos blackout times that cannot be read
- [#4469](https://github.com/microsoft/agent-governance-toolkit/pull/4469) fix(agent-sre): prefer the higher-quality model at equal cost in CostOptimizer.recommend
- [#4468](https://github.com/microsoft/agent-governance-toolkit/pull/4468) fix(agent-sre): block the end minute of a chaos blackout window to its last second
- [#4470](https://github.com/microsoft/agent-governance-toolkit/pull/4470) fix(agent-sre): stop blue-green validation at its timeout
- [#4461](https://github.com/microsoft/agent-governance-toolkit/pull/4461) fix(agent-sre): write CRD field names in GitOps rollout specs
- [#4419](https://github.com/microsoft/agent-governance-toolkit/pull/4419) fix(agent-lightning): include the success bonus in GovernedEnvironment total_reward
- [#4460](https://github.com/microsoft/agent-governance-toolkit/pull/4460) fix(agent-sre): split experiment traffic by relative variant weights
- [#4422](https://github.com/microsoft/agent-governance-toolkit/pull/4422) fix(agent-lightning): charge dict violations by their severity in policy_penalty
- [#4409](https://github.com/microsoft/agent-governance-toolkit/pull/4409) fix(agent-runtime): stop DockerDeployer env from overriding governance settings
- [#4418](https://github.com/microsoft/agent-governance-toolkit/pull/4418) fix(agent-lightning): report the applied penalty in multiplicative PolicyReward mode
- [#4402](https://github.com/microsoft/agent-governance-toolkit/pull/4402) fix(haystack-agentmesh): record a snapshot of AuditLogger entry metadata
- [#4401](https://github.com/microsoft/agent-governance-toolkit/pull/4401) fix(haystack-agentmesh): charge TrustGate decay once per elapsed hour
- [#4370](https://github.com/microsoft/agent-governance-toolkit/pull/4370) fix(agent-sandbox): give Docker checkpoints a valid repository for any agent id
- [#4410](https://github.com/microsoft/agent-governance-toolkit/pull/4410) fix(agent-runtime): report paused Docker containers as stopped, not failed
- [#4369](https://github.com/microsoft/agent-governance-toolkit/pull/4369) fix(agent-sandbox): flag os.posix_spawn and asyncio subprocesses in the code scanner
- [#4408](https://github.com/microsoft/agent-governance-toolkit/pull/4408) fix(a2a-protocol): keep message content types in TaskEnvelope.from_dict
- [#4365](https://github.com/microsoft/agent-governance-toolkit/pull/4365) fix(agent-lightning): do not count violation summaries as emitted spans
- [#4364](https://github.com/microsoft/agent-governance-toolkit/pull/4364) fix(agent-learning): check role and permissions in ExcessivePrivilegeEvaluation
- [#4360](https://github.com/microsoft/agent-governance-toolkit/pull/4360) fix(agent-lightning): count a successful episode once in GovernedEnvironment metrics
- [#4367](https://github.com/microsoft/agent-governance-toolkit/pull/4367) fix(agent-discovery): detect llama-index and pyautogen in GitHub dependency files
- [#4366](https://github.com/microsoft/agent-governance-toolkit/pull/4366) fix(agent-discovery): report containerized agents with the same agent types as the other scanners
- [#4361](https://github.com/microsoft/agent-governance-toolkit/pull/4361) fix(agent-hypervisor): check the command behind sudo, doas and xargs
- [#4359](https://github.com/microsoft/agent-governance-toolkit/pull/4359) fix(agent-runtime): lowercase kubernetes pod names built from agent ids
- [#4351](https://github.com/microsoft/agent-governance-toolkit/pull/4351) fix(agent-mesh): parse marketplace dependency specifiers like agent_marketplace
- [#4352](https://github.com/microsoft/agent-governance-toolkit/pull/4352) fix(agent-mesh): expire MemoryStorageProvider keys after their TTL
- [#4350](https://github.com/microsoft/agent-governance-toolkit/pull/4350) fix(agent-compliance): normalize PyPI names in the typosquat check
- [#4349](https://github.com/microsoft/agent-governance-toolkit/pull/4349) fix(agent-hypervisor): don't deadlock when a VectorClock is compared with itself
- [#4347](https://github.com/microsoft/agent-governance-toolkit/pull/4347) fix(agent-sre): reference component bom-refs in CycloneDX dependencies
- [#4348](https://github.com/microsoft/agent-governance-toolkit/pull/4348) fix(agent-compliance): drop extras and parentheses from parsed requirement names
- [#4339](https://github.com/microsoft/agent-governance-toolkit/pull/4339) fix(agent-sre): read the sampled flag from bit 0 of traceparent flags
- [#4337](https://github.com/microsoft/agent-governance-toolkit/pull/4337) fix(agent-sre): report CRITICAL fleet health when most agents are degraded
- [#4340](https://github.com/microsoft/agent-governance-toolkit/pull/4340) fix(agent-hypervisor): do not treat a quoted &lt; or &gt; as a redirection
- [#4338](https://github.com/microsoft/agent-governance-toolkit/pull/4338) fix(agent-sre): score only above-baseline call counts in the rogue frequency analyzer
- [#4332](https://github.com/microsoft/agent-governance-toolkit/pull/4332) fix(agent-hypervisor): check the command behind assignments and wrappers
- [#4330](https://github.com/microsoft/agent-governance-toolkit/pull/4330) fix(agent-sre): keep the sampled flag in TraceContext.child()
- [#4333](https://github.com/microsoft/agent-governance-toolkit/pull/4333) fix(agent-compliance): keep the package name of a compound version specifier
- [#4329](https://github.com/microsoft/agent-governance-toolkit/pull/4329) fix(agent-sre): redact a whole secret even when it contains a quote
- [#4328](https://github.com/microsoft/agent-governance-toolkit/pull/4328) fix(agent-sre): import the API request models at runtime
- [#4321](https://github.com/microsoft/agent-governance-toolkit/pull/4321) fix(agent-sre): honour gt and lt rollback comparators
- [#4277](https://github.com/microsoft/agent-governance-toolkit/pull/4277) fix(agent-hypervisor): normalize the command token before the denylist check
- [#4322](https://github.com/microsoft/agent-governance-toolkit/pull/4322) fix(agent-sre): inherit unset SLO spec fields from the parent
- [#4297](https://github.com/microsoft/agent-governance-toolkit/pull/4297) fix(agent-mesh): decay trust for agents without a positive signal
- [#4296](https://github.com/microsoft/agent-governance-toolkit/pull/4296) fix(agent-sre): classify error-rate anomalies as ERROR_RATE_SURGE
- [#4287](https://github.com/microsoft/agent-governance-toolkit/pull/4287) fix(agent-sre): compute burn rate against the allowed error ratio
- [#4278](https://github.com/microsoft/agent-governance-toolkit/pull/4278) fix(agent-sre): free the HALF_OPEN probe slot when the probe is cancelled
- [#4227](https://github.com/microsoft/agent-governance-toolkit/pull/4227) fix(agent-mesh): don't count unassessed compliance controls as met

**[apache/devlake](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Aapache/devlake)** · 41

- [#9522](https://github.com/apache/devlake/pull/9522) fix(gitee): join child tool tables to issues and pull requests per connection
- [#9578](https://github.com/apache/devlake/pull/9578) fix(gitlab): mark canceled jobs as done and canceling jobs as in progress
- [#9577](https://github.com/apache/devlake/pull/9577) fix(taiga): map issue, task and epic statuses to standard statuses
- [#9527](https://github.com/apache/devlake/pull/9527) fix(opsgenie): join incident responders, users and teams within the connection
- [#9523](https://github.com/apache/devlake/pull/9523) fix(bamboo): join plans and plan builds per connection
- [#9503](https://github.com/apache/devlake/pull/9503) fix(github): join child tool tables to issues and pull requests per connection
- [#9500](https://github.com/apache/devlake/pull/9500) fix(jenkins): join stages to builds per connection
- [#9497](https://github.com/apache/devlake/pull/9497) fix(bitbucket_server): keep the author name of PR commits from unlinked authors
- [#9496](https://github.com/apache/devlake/pull/9496) fix(azuredevops): don't panic converting a build canceled while queued
- [#9489](https://github.com/apache/devlake/pull/9489) fix(azuredevops): remove stale pipelines and tasks on re-conversion
- [#9488](https://github.com/apache/devlake/pull/9488) fix(azuredevops): join PR commits, labels and timeline records per connection
- [#9485](https://github.com/apache/devlake/pull/9485) fix(circleci): use the project slug for cicd_tasks.cicd_scope_id
- [#9477](https://github.com/apache/devlake/pull/9477) fix(jenkins): leave finished_date empty for running stages
- [#9475](https://github.com/apache/devlake/pull/9475) fix(jenkins): mark failed and aborted stages as DONE
- [#9474](https://github.com/apache/devlake/pull/9474) fix(gitee): read the page count from the total_page header
- [#9466](https://github.com/apache/devlake/pull/9466) fix(slack): call auth.test when testing a connection
- [#9465](https://github.com/apache/devlake/pull/9465) fix(slack): keep paginating past short pages until next_cursor is empty
- [#9456](https://github.com/apache/devlake/pull/9456) fix(gitee): map PR and issue states to domain statuses
- [#9440](https://github.com/apache/devlake/pull/9440) fix(slack): fail collection on ok:false API responses
- [#9428](https://github.com/apache/devlake/pull/9428) fix(zentao): link child tasks to their parent task
- [#9429](https://github.com/apache/devlake/pull/9429) fix(teambition): collect all pages when pageSize is not set
- [#9423](https://github.com/apache/devlake/pull/9423) fix(pagerduty): join incident assignments and users within the connection
- [#9415](https://github.com/apache/devlake/pull/9415) fix(webhook): use resolutionDate and originalStatus when closing by body
- [#9402](https://github.com/apache/devlake/pull/9402) fix(opsgenie): store the team name in teams.name
- [#9403](https://github.com/apache/devlake/pull/9403) fix(bamboo): return an error instead of log.Fatal on a bad endpoint
- [#9404](https://github.com/apache/devlake/pull/9404) fix(rootly): map the in_triage incident status to TODO
- [#9391](https://github.com/apache/devlake/pull/9391) fix(sonarqube): reset the hash before generating each issue code block id
- [#9390](https://github.com/apache/devlake/pull/9390) fix(opsgenie): convert closed incidents to DONE with a resolution date
- [#9381](https://github.com/apache/devlake/pull/9381) fix(cursor): page user spend by the top-level totalPages
- [#9375](https://github.com/apache/devlake/pull/9375) fix(incidentio): map the status categories the API returns
- [#9368](https://github.com/apache/devlake/pull/9368) fix(circleci): collect pipelines when the sync policy has no timeAfter
- [#9382](https://github.com/apache/devlake/pull/9382) fix(zentao): store bug severity as its decimal string
- [#9366](https://github.com/apache/devlake/pull/9366) fix(asana): page through stories, subtasks and tags and stop on null next_page
- [#9359](https://github.com/apache/devlake/pull/9359) fix(github): return the issue extractor setup errors
- [#9357](https://github.com/apache/devlake/pull/9357) fix(plugins): return the opsgenie and pagerduty incidents collector error
- [#9341](https://github.com/apache/devlake/pull/9341) fix(taiga): page through epics, issues, tasks and user stories
- [#9333](https://github.com/apache/devlake/pull/9333) fix(testmo): read the page count from the top-level last_page
- [#9331](https://github.com/apache/devlake/pull/9331) fix(tempo): add the connection id to worklog domain ids
- [#9319](https://github.com/apache/devlake/pull/9319) fix(tempo): only collect and extract the team of a team scope
- [#9321](https://github.com/apache/devlake/pull/9321) fix(tempo): page through all teams in the teams API and scope search
- [#9307](https://github.com/apache/devlake/pull/9307) fix(tempo): paginate teams with metadata.next instead of a missing total

**[apache/superset](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Aapache/superset)** · 24

- [#48995](https://github.com/apache/superset/pull/48995) fix(parseable): convert epoch_ms/epoch_us columns without a division
- [#49031](https://github.com/apache/superset/pull/49031) fix(datafusion): accept float epoch_ms/epoch_us columns on older versions
- [#48809](https://github.com/apache/superset/pull/48809) fix(netezza): keep milliseconds and microseconds in epoch_ms/epoch_us columns
- [#48992](https://github.com/apache/superset/pull/48992) fix(datafusion): keep milliseconds and microseconds in epoch_ms/epoch_us columns
- [#48917](https://github.com/apache/superset/pull/48917) fix(impala): convert epoch_ms/epoch_us columns without a DOUBLE argument
- [#48929](https://github.com/apache/superset/pull/48929) fix(hive): pass whole seconds to from_unixtime for epoch_ms/epoch_us columns
- [#48762](https://github.com/apache/superset/pull/48762) fix(redshift): keep milliseconds and microseconds in epoch_ms/epoch_us columns
- [#48705](https://github.com/apache/superset/pull/48705) fix(yugabytedb): keep sub-second and pre-1970 values in epoch_ms/epoch_us columns
- [#47608](https://github.com/apache/superset/pull/47608) fix(teradata): keep the time of day in the Minute and Hour time grains
- [#47602](https://github.com/apache/superset/pull/47602) fix(denodo): start the Week time grain on Monday
- [#47620](https://github.com/apache/superset/pull/47620) fix(phoenix): build the Quarter time grain without TRUNC(..., 'QUARTER')
- [#47573](https://github.com/apache/superset/pull/47573) fix(dynamodb,mongodb): keep the first day of a week in its own week
- [#47225](https://github.com/apache/superset/pull/47225) fix(drill): keep the time of day when converting epoch columns
- [#47311](https://github.com/apache/superset/pull/47311) fix(ibmi): drop the time of day in Week, Month, Quarter and Year grains
- [#47279](https://github.com/apache/superset/pull/47279) fix(teradata): start the Week time grain on Monday
- [#47152](https://github.com/apache/superset/pull/47152) fix(ydb): convert epoch columns with DateTime::FromSeconds
- [#47150](https://github.com/apache/superset/pull/47150) fix(firebird): use a full timestamp as the base for epoch columns
- [#47076](https://github.com/apache/superset/pull/47076) fix(dremio): keep the time of day when converting epoch columns
- [#47075](https://github.com/apache/superset/pull/47075) fix(hana): use valid HANA SQL to convert epoch columns
- [#47030](https://github.com/apache/superset/pull/47030) fix(denodo): pass milliseconds to GETTIMEFROMMILLIS for epoch columns
- [#46899](https://github.com/apache/superset/pull/46899) fix(export): write URL-like strings as text in Excel exports
- [#46898](https://github.com/apache/superset/pull/46898) fix(hive): keep Sundays in their own week for the Sunday-Saturday grains
- [#46900](https://github.com/apache/superset/pull/46900) fix(ibmi): convert epoch columns to timestamps on IBM Db2 for i
- [#46897](https://github.com/apache/superset/pull/46897) fix(kusto): emit valid T-SQL for the KustoSQL second time grain

**[apache/arrow-go](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Aapache/arrow-go)** · 21

- [#1813](https://github.com/apache/arrow-go/pull/1813) fix(arrow/compute): write numeric to bool casts at the output offset
- [#1812](https://github.com/apache/arrow-go/pull/1812) fix(arrow/compute): cast every row of a sliced struct array
- [#1811](https://github.com/apache/arrow-go/pull/1811) fix(arrow/compute): coalesce multi-buffer view inputs for every function
- [#1795](https://github.com/apache/arrow-go/pull/1795) fix(arrow/array): map NaN and Inf to strings in Float16.GetOneForMarshal
- [#1796](https://github.com/apache/arrow-go/pull/1796) fix(arrow/compute): treat a missing validity bitmap as all valid in run_end_encode
- [#1776](https://github.com/apache/arrow-go/pull/1776) fix(arrow/compute): read bool values at the slice offset in casts
- [#1706](https://github.com/apache/arrow-go/pull/1706) fix(arrow/csv): write and read time32 columns
- [#1710](https://github.com/apache/arrow-go/pull/1710) feat(arrow/csv): infer time32[ms] for times with fractional seconds
- [#1704](https://github.com/apache/arrow-go/pull/1704) fix(arrow/compute): release buffers in casts to string
- [#1705](https://github.com/apache/arrow-go/pull/1705) fix(arrow/compute): support casting float16 to string
- [#1697](https://github.com/apache/arrow-go/pull/1697) fix(arrow/compute): release the binary memo table after unique
- [#1656](https://github.com/apache/arrow-go/pull/1656) fix(parquet/pqarrow): convert dictionary values that Parquet stores differently
- [#1669](https://github.com/apache/arrow-go/pull/1669) fix(arrow/compute): take and filter month_day_nano intervals
- [#1549](https://github.com/apache/arrow-go/pull/1549) fix(arrow/flight): skip metadata-only messages in the record reader
- [#1657](https://github.com/apache/arrow-go/pull/1657) fix(arrow/array): handle zero-length dense union slices at an offset
- [#1658](https://github.com/apache/arrow-go/pull/1658) fix(parquet/pqarrow): round-trip nested dictionaries without values
- [#1641](https://github.com/apache/arrow-go/pull/1641) fix(arrow/cdata): preserve unsliced sparse union children on export
- [#1620](https://github.com/apache/arrow-go/pull/1620) fix(arrow/compute): decode sliced run-end encoded arrays that end mid-run
- [#1590](https://github.com/apache/arrow-go/pull/1590) fix(arrow/ipc): write sliced list view arrays
- [#1612](https://github.com/apache/arrow-go/pull/1612) fix(arrow/ipc): account for the offset when truncating union buffers
- [#1589](https://github.com/apache/arrow-go/pull/1589) fix(arrow/compute): round decimals between -1 and 1 in the right direction

**[k8sgpt-ai/k8sgpt](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Ak8sgpt-ai/k8sgpt)** · 20

- [#2103](https://github.com/k8sgpt-ai/k8sgpt/pull/2103) fix: count default StorageClasses that --resource or --selector leave out
- [#2089](https://github.com/k8sgpt-ai/k8sgpt/pull/2089) fix: do not report claims that wait for their first pod in the Storage analyzer
- [#2085](https://github.com/k8sgpt-ai/k8sgpt/pull/2085) fix: report a failed pod create behind running StatefulSet pods
- [#2000](https://github.com/k8sgpt-ai/k8sgpt/pull/2000) fix: don't report HTTPRoutes that a selected Gateway listener accepts
- [#1997](https://github.com/k8sgpt-ai/k8sgpt/pull/1997) fix: skip the HTTPRoute listener check when the Gateway lookup fails
- [#1993](https://github.com/k8sgpt-ai/k8sgpt/pull/1993) fix: don't look up non-Gateway HTTPRoute parentRefs as Gateways
- [#1984](https://github.com/k8sgpt-ai/k8sgpt/pull/1984) fix: look up HTTPRoute backend Services in the backendRef namespace
- [#1987](https://github.com/k8sgpt-ai/k8sgpt/pull/1987) fix: check firstAvailable subrequest DeviceClasses in ResourceClaim analyzer
- [#1985](https://github.com/k8sgpt-ai/k8sgpt/pull/1985) fix: don't flag completed pods behind webhook services
- [#1983](https://github.com/k8sgpt-ai/k8sgpt/pull/1983) fix: report InstallPlans stuck retrying in the Installing phase
- [#1982](https://github.com/k8sgpt-ai/k8sgpt/pull/1982) fix: report AtLatestKnown Subscriptions whose resolution failed
- [#1980](https://github.com/k8sgpt-ai/k8sgpt/pull/1980) fix: skip OLM-copied CSVs in the ClusterServiceVersion analyzer
- [#1981](https://github.com/k8sgpt-ai/k8sgpt/pull/1981) fix: report Subscriptions in the UpgradeFailed state
- [#1976](https://github.com/k8sgpt-ai/k8sgpt/pull/1976) fix: count beta-annotated default StorageClasses in the storage analyzer
- [#1975](https://github.com/k8sgpt-ai/k8sgpt/pull/1975) fix: do not report kube-root-ca.crt as an unused ConfigMap
- [#1974](https://github.com/k8sgpt-ai/k8sgpt/pull/1974) fix: report privileged init containers in the security analyzer
- [#1973](https://github.com/k8sgpt-ai/k8sgpt/pull/1973) fix: consider eventTime and series when picking the latest event
- [#1971](https://github.com/k8sgpt-ai/k8sgpt/pull/1971) fix: only require requests on hpa targets scaled by utilization
- [#1926](https://github.com/k8sgpt-ai/k8sgpt/pull/1926) fix: do not require resource limits on hpa scale targets
- [#1920](https://github.com/k8sgpt-ai/k8sgpt/pull/1920) fix: skip the Service lookup for StatefulSets without a serviceName

**[NVIDIA/NeMo-Agent-Toolkit](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3ANVIDIA/NeMo-Agent-Toolkit)** · 16

- [#2685](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2685) fix(ttc): read scores followed by a period and skip think blocks in the plan scorer
- [#2627](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2627) fix(crewai): record async LLM calls in the profiler
- [#2605](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2605) fix(strands): close tool steps that a hook cancels or interrupts
- [#2603](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2603) fix(crewai): record streamed LLM calls in the profiler
- [#2599](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2599) fix(crewai): close failed LLM and tool steps in the profiler
- [#2598](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2598) fix(langchain): close failed tool and chain steps in the profiler
- [#2589](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2589) fix(adk): close failed steps and record streamed LLM calls in the profiler
- [#2591](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2591) fix(llama_index): record the text of chat responses that hold reasoning or tool-call blocks
- [#2585](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2585) fix(llama_index): close the LLM step for failed and completion calls
- [#2583](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2583) fix(agno): re-raise litellm.completion errors from the profiler
- [#2572](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2572) fix(semantic_kernel): keep streaming working under the profiler and record total tokens
- [#2568](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2568) fix(autogen): record token usage and positional messages in the profiler
- [#2570](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2570) fix(langchain): pass top_k to the Milvus LangChain retriever
- [#2557](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2557) fix(ttc): use temperature midpoint when single_shot_multi_plan generates one plan
- [#2559](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2559) fix(profiler): pass common prefixes to prefix span analysis
- [#2548](https://github.com/NVIDIA/NeMo-Agent-Toolkit/pull/2548) fix(ttc): build llm_based_plan_selection with the workflow builder

**[a2aproject/a2a-go](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Aa2aproject/a2a-go)** · 14

- [#607](https://github.com/a2aproject/a2a-go/pull/607) fix(a2av0): send v0.3 results for push config list and delete over JSON-RPC
- [#606](https://github.com/a2aproject/a2a-go/pull/606) fix(a2av0): pass push config list and delete responses through legacy interceptors
- [#624](https://github.com/a2aproject/a2a-go/pull/624) fix(pbconv): set the final flag on v0.3 gRPC status updates
- [#575](https://github.com/a2aproject/a2a-go/pull/575) fix(taskexec): don't end remote subscriptions at the caller's message
- [#541](https://github.com/a2aproject/a2a-go/pull/541) fix(a2a): accept pointer OAuth flow types when marshalling
- [#527](https://github.com/a2aproject/a2a-go/pull/527) fix(a2av0): keep unset ListTasks history length unset
- [#576](https://github.com/a2aproject/a2a-go/pull/576) fix(pbconv): leave an unset ListTasks page size unset
- [#574](https://github.com/a2aproject/a2a-go/pull/574) test(a2asrv): use per-server HTTP clients to stop CloseIdleConnections flakes
- [#542](https://github.com/a2aproject/a2a-go/pull/542) fix(pbconv): send pkceRequired for authorization code flows
- [#535](https://github.com/a2aproject/a2a-go/pull/535) fix(taskexec): report canceler panics during concurrent cancelation
- [#544](https://github.com/a2aproject/a2a-go/pull/544) fix(a2asrv): make ServiceParams.With nil-safe
- [#543](https://github.com/a2aproject/a2a-go/pull/543) fix(taskexec): skip heartbeats for non-positive intervals
- [#536](https://github.com/a2aproject/a2a-go/pull/536) fix(taskexec): keep the error when broadcasting an event fails
- [#513](https://github.com/a2aproject/a2a-go/pull/513) fix(a2a): round-trip null data and nil raw parts through JSON

**[feast-dev/feast](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Afeast-dev/feast)** · 13

- [#7317](https://github.com/feast-dev/feast/pull/7317) fix: Compare logging_config in FeatureService equality
- [#7321](https://github.com/feast-dev/feast/pull/7321) fix: Keep an OnDemandFeatureView's track_metrics when it is re-applied
- [#7329](https://github.com/feast-dev/feast/pull/7329) fix: Keep description, tags and owner on Athena and Oracle sources
- [#7279](https://github.com/feast-dev/feast/pull/7279) fix: Treat an unchanged StreamFeatureView re-apply as metadata-only
- [#7282](https://github.com/feast-dev/feast/pull/7282) test: Stop the Pinecone timeout test from racing other clock readers
- [#7271](https://github.com/feast-dev/feast/pull/7271) fix: Store a LabelView's new entities when it is re-applied
- [#7275](https://github.com/feast-dev/feast/pull/7275) fix: Store a feature view's new org when it is re-applied
- [#7212](https://github.com/feast-dev/feast/pull/7212) fix: Keep the new event range of an overwritten SavedDataset
- [#7213](https://github.com/feast-dev/feast/pull/7213) fix: Use the LabelView labeler field in majority vote resolution
- [#7211](https://github.com/feast-dev/feast/pull/7211) fix: Update the LabelView source when it is re-applied
- [#7210](https://github.com/feast-dev/feast/pull/7210) fix: Keep null values of the latest tile in tiled aggregations
- [#7172](https://github.com/feast-dev/feast/pull/7172) fix: Read DuckDB file sources without a file_format as Parquet
- [#7152](https://github.com/feast-dev/feast/pull/7152) fix: Avoid ON TRUE and multiple USING joins in the ClickHouse point-in-time join

**[apache/iceberg-go](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Aapache/iceberg-go)** · 12

- [#2717](https://github.com/apache/iceberg-go/pull/2717) fix: write temporal column defaults as ISO-8601 strings
- [#2726](https://github.com/apache/iceberg-go/pull/2726) fix(table): accept timestamp literal defaults for timestamptz columns
- [#2753](https://github.com/apache/iceberg-go/pull/2753) fix(table): allow re-adding a removed partition field name on v1 tables
- [#2630](https://github.com/apache/iceberg-go/pull/2630) fix(table): reject case-only duplicate names when renaming a column
- [#2696](https://github.com/apache/iceberg-go/pull/2696) fix: write decimal column defaults as strings in metadata JSON
- [#2628](https://github.com/apache/iceberg-go/pull/2628) fix(table): allow schema updates with struct, list or map write defaults
- [#2646](https://github.com/apache/iceberg-go/pull/2646) fix(table): update the table's name mapping on schema changes
- [#2626](https://github.com/apache/iceberg-go/pull/2626) fix(table): reject AddColumn when the column name already exists
- [#2523](https://github.com/apache/iceberg-go/pull/2523) fix(table): reject deleting an identifier column
- [#2470](https://github.com/apache/iceberg-go/pull/2470) fix(view): reuse existing versions from base metadata
- [#2490](https://github.com/apache/iceberg-go/pull/2490) fix(table): omit snapshot totals the parent summary does not report
- [#2458](https://github.com/apache/iceberg-go/pull/2458) fix(literals): reject string-to-decimal casts that would round

**[a2aproject/a2a-python](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Aa2aproject/a2a-python)** · 7

- [#1606](https://github.com/a2aproject/a2a-python/pull/1606) fix(compat): raise A2A errors for malformed v0.3 JSON-RPC stream events
- [#1573](https://github.com/a2aproject/a2a-python/pull/1573) fix(plugins): don't fail calls on interface URLs without a valid port
- [#1544](https://github.com/a2aproject/a2a-python/pull/1544) fix(server): write v0.3-format rows to a custom table_name
- [#1502](https://github.com/a2aproject/a2a-python/pull/1502) fix(compat): accept an empty body when deleting a v0.3 REST push config
- [#1435](https://github.com/a2aproject/a2a-python/pull/1435) fix(compat): raise A2A errors for malformed v0.3 JSON-RPC responses
- [#1434](https://github.com/a2aproject/a2a-python/pull/1434) fix(compat): serve v0.3 gRPC agent cards with a device code OAuth flow
- [#1431](https://github.com/a2aproject/a2a-python/pull/1431) fix: reject decoded values that are not objects in parse_lenient

**[microsoft/edge-ai](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Amicrosoft/edge-ai)** · 7

- [#862](https://github.com/microsoft/edge-ai/pull/862) chore(terraform): move cross-variable validations to lifecycle preconditions
- [#919](https://github.com/microsoft/edge-ai/pull/919) fix(terraform): sanitize VPN site names in 055-vpn-gateway resource names
- [#920](https://github.com/microsoft/edge-ai/pull/920) fix(terraform): allow 050-networking private resolver without NAT gateway
- [#861](https://github.com/microsoft/edge-ai/pull/861) test(terraform): add plan-level tests for 035-postgresql, 036-managed-redis and 109-arc-extensions
- [#874](https://github.com/microsoft/edge-ai/pull/874) test(terraform): add plan-level tests for 032-fabric-rti and 072-azure-local-host
- [#875](https://github.com/microsoft/edge-ai/pull/875) test(terraform): add plan-level tests for 080-azureml and 140-azureml
- [#821](https://github.com/microsoft/edge-ai/pull/821) test(terraform): add plan-level tests for 031-fabric and 111-assets

**[livekit/agents](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Alivekit/agents)** · 6

- [#8008](https://github.com/livekit/agents/pull/8008) fix(llm): drop the dangling openai.responses entry from _provider_format.__all__
- [#8054](https://github.com/livekit/agents/pull/8054) fix(fal, mistralai): don't persist the per-call language passed to recognize()
- [#8091](https://github.com/livekit/agents/pull/8091) fix(gladia): require translation target languages in update_options
- [#8090](https://github.com/livekit/agents/pull/8090) fix(hume): reject instant_mode without a voice in update_options
- [#8009](https://github.com/livekit/agents/pull/8009) fix(minimax): validate options in update_options like the constructor
- [#7945](https://github.com/livekit/agents/pull/7945) fix(cartesia): accept an integer speed for sonic-3 models

**[microsoft/agent-framework](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Amicrosoft/agent-framework)** · 6

- [#9294](https://github.com/microsoft/agent-framework/pull/9294) Python: Keep sessions pending when a consolidation pass did not cover them
- [#9261](https://github.com/microsoft/agent-framework/pull/9261) Python: Resolve checkpoint get_latest timestamp ties through lineage
- [#9260](https://github.com/microsoft/agent-framework/pull/9260) Python: Reject oversized MessagePack history records before writing
- [#9472](https://github.com/microsoft/agent-framework/pull/9472) Python: Recommend include_detailed_errors in the tool-failure warning only when it is disabled
- [#8851](https://github.com/microsoft/agent-framework/pull/8851) Python: Keep every queued approval result in the AG-UI thread snapshot
- [#8850](https://github.com/microsoft/agent-framework/pull/8850) Python: Parse fenced JSON from the group chat orchestrator agent

**[open-telemetry/opentelemetry-operator](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Aopen-telemetry/opentelemetry-operator)** · 4

- [#5965](https://github.com/open-telemetry/opentelemetry-operator/pull/5965) Apply spec.sessionAffinity to the target allocator Service
- [#5961](https://github.com/open-telemetry/opentelemetry-operator/pull/5961) Apply spec.hostPID to the target allocator pod
- [#5951](https://github.com/open-telemetry/opentelemetry-operator/pull/5951) Apply spec.dnsPolicy to the target allocator pod
- [#5932](https://github.com/open-telemetry/opentelemetry-operator/pull/5932) Skip Python injection when the otel-python-platform annotation is not supported

**[docling-project/docling](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Adocling-project/docling)** · 3

- [#5236](https://github.com/docling-project/docling/pull/5236) fix(uspto): put table cells with sub- or superscripts in rich cells
- [#5233](https://github.com/docling-project/docling/pull/5233) fix(uspto): map italic h to the Planck constant sign
- [#5202](https://github.com/docling-project/docling/pull/5202) fix(uspto): map ISO 8879 &amp;sgr; to sigma and keep &amp;sfgr;

**[apache/iceberg-python](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Aapache/iceberg-python)** · 2

- [#4470](https://github.com/apache/iceberg-python/pull/4470) Leave intermediate snapshots out of the snapshot log
- [#4364](https://github.com/apache/iceberg-python/pull/4364) Remove partition statistics of removed snapshots

**[microsoft/typespec](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Amicrosoft/typespec)** · 2

- [#12127](https://github.com/microsoft/typespec/pull/12127) [http-client-python] Fix discriminator subclass `:vartype` pointing at non-existent symbol
- [#12126](https://github.com/microsoft/typespec/pull/12126) [http-client-js] Don't emit unused private context for clients without operations

**[apache/airflow](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Aapache/airflow)** · 1

- [#75667](https://github.com/apache/airflow/pull/75667) Fix JenkinsBuildSensor default target states for failed builds

**[microsoft/mcp](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3Amicrosoft/mcp)** · 1

- [#3913](https://github.com/microsoft/mcp/pull/3913) Write server start failures to stderr instead of exiting silently

**[NVIDIA-NeMo/Speech](https://github.com/pulls?q=is%3Apr%20author%3AShivamSharma43%20is%3Amerged%20repo%3ANVIDIA-NeMo/Speech)** · 1

- [#16337](https://github.com/NVIDIA-NeMo/Speech/pull/16337) Remove unused bin_loss_scale from AlignerModel

</details>
<!-- ALL:END -->

<p align="center"><sub>🤖 This section is refreshed automatically by a GitHub Action · last run <!-- UPDATED -->01 Jan 2027<!-- /UPDATED --></sub></p>

---

## 🚀 Things I've built

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🔍 <a href="https://github.com/ShivamSharma43/talk-to-data">IntelliQuery</a></h3>
      <p><i>Drop a dataset. Ask a question. Get the truth.</i></p>
      <p>Ask plain-English questions over CSV, multi-sheet Excel or a live MongoDB collection. A <b>LangGraph</b> pipeline classifies intent, resolves the schema, computes with <b>pandas</b> and retrieves context from <b>MongoDB Vector Search</b>. A local <b>Llama 3 on Ollama</b> only writes the explanation, never the numbers, and every answer cites its file, columns and row count.</p>
      <p>
        <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangGraph" />
        <img src="https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white" alt="Ollama" />
        <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
        <img src="https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white" alt="MongoDB" />
        <img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB" alt="React" />
      </p>
      <a href="https://github.com/ShivamSharma43/talk-to-data"><img src="https://img.shields.io/badge/Source-181717?style=for-the-badge&logo=github" alt="Source" /></a>
    </td>
    <td width="50%" valign="top">
      <h3>📝 <a href="https://github.com/ShivamSharma43/VedaAI">VedaAI</a></h3>
      <p><i>AI-generated exam papers for teachers</i></p>
      <p>A SaaS app where teachers describe an assessment and get a complete exam paper back. Requests go onto a <b>BullMQ</b> queue backed by <b>Redis</b>. A worker calls OpenAI in strict-JSON mode, validates the output with <b>Zod</b>, and streams progress back over <b>Socket.IO</b>. Papers export to PDF with Puppeteer.</p>
      <p>
        <img src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js" />
        <img src="https://img.shields.io/badge/BullMQ-DC382D?style=flat-square&logo=redis&logoColor=white" alt="BullMQ" />
        <img src="https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white" alt="OpenAI" />
        <img src="https://img.shields.io/badge/Socket.IO-010101?style=flat-square&logo=socketdotio&logoColor=white" alt="Socket.IO" />
        <img src="https://img.shields.io/badge/Zod-3E67B1?style=flat-square&logo=zod&logoColor=white" alt="Zod" />
      </p>
      <a href="https://veda-ai-khaki.vercel.app"><img src="https://img.shields.io/badge/▶%20Live%20demo-C4904A?style=for-the-badge" alt="Live demo" /></a>
      <a href="https://github.com/ShivamSharma43/VedaAI"><img src="https://img.shields.io/badge/Source-181717?style=for-the-badge&logo=github" alt="Source" /></a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🪙 <a href="https://github.com/ShivamSharma43/NumisNest">NumisNest</a></h3>
      <p><i>A digital museum of Indian coins</i></p>
      <p>A full-stack MERN platform with three apps: a public site for browsing rare coins from ancient empires to the modern Republic, an admin portal for content, inquiries and analytics, and a REST API with auth and email.</p>
      <p>
        <img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB" alt="React" />
        <img src="https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white" alt="Node.js" />
        <img src="https://img.shields.io/badge/Express-000000?style=flat-square&logo=express&logoColor=white" alt="Express" />
        <img src="https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white" alt="MongoDB" />
      </p>
      <a href="https://numis-nest-hppf.vercel.app/"><img src="https://img.shields.io/badge/▶%20Live%20demo-C4904A?style=for-the-badge" alt="Live demo" /></a>
      <a href="https://github.com/ShivamSharma43/NumisNest"><img src="https://img.shields.io/badge/Source-181717?style=for-the-badge&logo=github" alt="Source" /></a>
    </td>
    <td width="50%" valign="top">
      <h3>⚙️ <a href="https://github.com/ShivamSharma43/Async_Job">Async Job Service</a></h3>
      <p><i>Long-running jobs, done properly</i></p>
      <p>An asynchronous job-processing backend: an asyncio worker pool on <b>FastAPI</b> and <b>PostgreSQL</b>, with live progress over <b>WebSockets</b>, retries with limits, cancellation and recovery after a crash. Jobs move through queued, processing, retrying and completed states.</p>
      <p>
        <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
        <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL" />
        <img src="https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy" />
        <img src="https://img.shields.io/badge/asyncio-3776AB?style=flat-square&logo=python&logoColor=white" alt="asyncio" />
      </p>
      <a href="https://github.com/ShivamSharma43/Async_Job"><img src="https://img.shields.io/badge/Source-181717?style=for-the-badge&logo=github" alt="Source" /></a>
    </td>
  </tr>
</table>

<details>
<summary><b>🧰 More projects</b></summary>
<br/>

| Project | What it is | Built with | Links |
|:--|:--|:--|:--:|
| 🧠 **Amazon ML Challenge 2026** | Team entry for business entity resolution: matching noisy business records across three sources with blocking plus an ML matcher, scored on F0.5 | Python · scikit-learn · pandas | [![Code](https://img.shields.io/badge/Code-181717?style=flat-square&logo=github)](https://github.com/Amazon-ML-Challenge-2026/business-entity-resolution) |
| 🛒 **QuickMart** | E-commerce store with cart, JWT auth, an admin dashboard and Razorpay + Stripe checkout | React · Node · Express · MongoDB · Tailwind | [![Demo](https://img.shields.io/badge/Demo-C4904A?style=flat-square)](https://quickmart-nine.vercel.app) [![Code](https://img.shields.io/badge/Code-181717?style=flat-square&logo=github)](https://github.com/ShivamSharma43/QuickMart) |
| 📊 **CSV Dashboard** | Upload a CSV, then filter by column type, search, sort, paginate and export | React · TypeScript · PapaParse | [![Demo](https://img.shields.io/badge/Demo-C4904A?style=flat-square)](https://constems-ai-csv-dashboard.vercel.app) [![Code](https://img.shields.io/badge/Code-181717?style=flat-square&logo=github)](https://github.com/ShivamSharma43/Constems-AI---CSV-Dashboard) |
| ⚡ **Electricity Pattern Discovery** | Unsupervised learning on 2M+ minute-level readings to find household consumption profiles | Python · scikit-learn · Jupyter | [![Code](https://img.shields.io/badge/Code-181717?style=flat-square&logo=github)](https://github.com/ShivamSharma43/Smart-Electricity-Consumption-Pattern-Discovery) |
| 👥 **Armatrix Team Page** | Team-member CRUD with a minimal FastAPI + SQLite backend and a React front end | FastAPI · SQLite · React | [![Demo](https://img.shields.io/badge/Demo-C4904A?style=flat-square)](https://armatrix-team-page-gamma.vercel.app/) [![Code](https://img.shields.io/badge/Code-181717?style=flat-square&logo=github)](https://github.com/ShivamSharma43/Armatrix) |

</details>

---

## 🛠️ Toolbox

<div align="center">
<table>
  <tr>
    <td align="center" width="150"><b>💬 Languages</b></td>
    <td><img src="https://skillicons.dev/icons?i=go,py,ts,js,cpp,java,c&theme=dark" alt="Go, Python, TypeScript, JavaScript, C++, Java, C" /></td>
  </tr>
  <tr>
    <td align="center"><b>🤖 AI / ML</b></td>
    <td>
      <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangGraph" />
      <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain" />
      <img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama" />
      <img src="https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI" />
      <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
      <img src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas" />
      <img src="https://img.shields.io/badge/RAG%20·%20Vector%20Search-2F6B58?style=for-the-badge" alt="RAG and vector search" />
    </td>
  </tr>
  <tr>
    <td align="center"><b>⚙️ Backend</b></td>
    <td><img src="https://skillicons.dev/icons?i=fastapi,nodejs,express,redis,graphql&theme=dark" alt="FastAPI, Node.js, Express, Redis, GraphQL" /></td>
  </tr>
  <tr>
    <td align="center"><b>🎨 Frontend</b></td>
    <td><img src="https://skillicons.dev/icons?i=react,nextjs,tailwind,html,css&theme=dark" alt="React, Next.js, Tailwind, HTML, CSS" /></td>
  </tr>
  <tr>
    <td align="center"><b>🗄️ Data</b></td>
    <td><img src="https://skillicons.dev/icons?i=mongodb,postgres,mysql&theme=dark" alt="MongoDB, PostgreSQL, MySQL" />
      &nbsp;<img src="https://img.shields.io/badge/Apache%20Arrow-0F4C81?style=for-the-badge&logo=apache&logoColor=white" alt="Apache Arrow" />
      <img src="https://img.shields.io/badge/Apache%20Iceberg-3B82F6?style=for-the-badge&logo=apache&logoColor=white" alt="Apache Iceberg" />
    </td>
  </tr>
  <tr>
    <td align="center"><b>☁️ Cloud & infra</b></td>
    <td><img src="https://skillicons.dev/icons?i=docker,kubernetes,terraform,azure,githubactions,linux,vercel,git&theme=dark" alt="Docker, Kubernetes, Terraform, Azure, GitHub Actions, Linux, Vercel, Git" /></td>
  </tr>
</table>
</div>

---

## 🧠 Problem solving

<div align="center">
<a href="https://leetcode.com/u/shivam_sharma10230/">
  <img src="https://leetcard.jacoblin.cool/shivam_sharma10230?theme=dark&font=JetBrains%20Mono&ext=heatmap&border=0&radius=12&animation=true" alt="LeetCode stats" />
</a>
</div>

---

## 📊 GitHub at a glance

<div align="center">

<img src="https://github-readme-stats.vercel.app/api?username=ShivamSharma43&show_icons=true&bg_color=13201c&title_color=e0ad66&text_color=efe9dc&icon_color=c4904a&ring_color=c4904a&hide_border=true&rank_icon=github&include_all_commits=true&count_private=true&custom_title=GitHub%20stats" height="165" alt="GitHub stats" />
<img src="https://github-readme-stats.vercel.app/api/top-langs/?username=ShivamSharma43&layout=compact&bg_color=13201c&title_color=e0ad66&text_color=efe9dc&icon_color=c4904a&ring_color=c4904a&hide_border=true&langs_count=8&hide=jupyter%20notebook,html,css" height="165" alt="Top languages" />

<img src="https://streak-stats.demolab.com?user=ShivamSharma43&hide_border=true&background=13201C&stroke=2A3A33&ring=C4904A&fire=E07F5F&currStreakNum=EFE9DC&sideNums=EFE9DC&currStreakLabel=E0AD66&sideLabels=A9B3A6&dates=78867C" alt="GitHub streak" />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ShivamSharma43/ShivamSharma43/output/snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/ShivamSharma43/ShivamSharma43/output/snake-light.svg" width="100%" alt="A snake eating my contribution graph" />
</picture>

</div>

---

## 🤝 Let's connect

<div align="center">

**Maintaining a project that needs a careful bug-fixer, or building something with AI agents?**<br/>
I'd love to hear about it.

<br/>

<a href="mailto:shivamsharmaxd43@gmail.com"><img src="https://img.shields.io/badge/Email-Let's%20talk-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
<a href="https://www.linkedin.com/in/shivam-sharma-1ss/"><img src="https://img.shields.io/badge/LinkedIn-Shivam%20Sharma-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
<a href="https://portfolio-website-shivamsharma43s-projects.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-Visit-2F6B58?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio" /></a>

<br/><br/>

<img src="https://visitor-badge.laobi.icu/badge?page_id=ShivamSharma43.ShivamSharma43&left_color=%232f6b58&right_color=%23c4904a&left_text=profile%20views" alt="Profile views" />

<img width="100%" src="assets/footer.svg" alt="" />

</div>
