<p align="center">
  <img src="./assets/cover.webp" alt="Maverick Cui, AI Solution Architect at ByteDance: a stone arch with a red keystone" width="100%">
</p>

<p align="right"><b>English</b> · <a href="./README.zh-CN.md">简体中文</a></p>

**AI Solution Architect at ByteDance.** Founder before that.

Since 2023 I've worked on the unglamorous half of AI — agent runtimes, device memory, risk decisioning — at Baidu, Xiaomi and SAS. My own ventures have gone through Antler and other top-tier accelerators.

The conclusion hasn't changed: the model is never the hard part. Everything around it is. That's what I build now for growth-stage AI companies — LLM, video and world-model workloads, from demo to deployed.

---

## Selected Work

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/system-map-dark.svg">
    <img src="./assets/system-map-light.svg" alt="Five layers and the projects in each: control plane (EnterOS), skills and runtime (Agent-Skills-Hunter, Auto-Evolution), evidence (ASX Investigation Agent), evaluation (PersonaBench, LLM-Eval-Doc-Skill), edge and silicon (FengYu)" width="100%">
  </picture>
</p>

**[EnterOS](https://github.com/EnterOS-AI/enter-os-core)** · co-founder, with Hongming Wang · <sub>Go · Next.js · Python</sub><br/>
An operating system for agent teams. Claude Code, Codex, Hermes and OpenClaw run behind one workspace contract, and the org chart decides delegation, approvals and memory access. Source-available under BSL 1.1.

**[ASX Investigation Agent](https://github.com/MavCui/ASX-Investigation-Agent)** · <sub>Python · FastAPI · React · Gemini</sub><br/>
Explains unusual moves in Australian equities. Source documents are frozen by SHA-256 before the model reads them, and every published claim must resolve to one. When the evidence falls short, it abstains.

**[Agent-Skills-Hunter](https://github.com/MavCui/Agent-Skills-Hunter)** · ![stars](https://img.shields.io/github/stars/MavCui/Agent-Skills-Hunter?style=flat-square&label=stars&color=1F5C3A)<br/>
47 curated agent skills in one repository, with a CLI that switches each one on or off per IDE. CI checks the structure of every skill.

**[PersonaBench](https://github.com/MavCui/LLM-Personification-Eval)** · <sub>Python · FastAPI · React</sub><br/>
Tests whether a companion model remembers the user or only sounds like it does. Three separate models play the user, the subject and the judge; the result is one memory index with the evidence attached.

**[FengYu 风御](https://github.com/MavCui/nvidia-dpu-cybersec-defense-system)** · 2025 NVIDIA DPU Hackathon champion, with Zeke and Yan Yang · <sub>PyTorch · Flask · DOCA</sub><br/>
Network defense designed for BlueField DPUs. Rules and an LSTM score traffic together, and the result selects a defense strategy. The public demo runs on simulated telemetry, so you can try it without the hardware.

**[Code-2-Video-Lab](https://github.com/MavCui/Code-2-Video-Lab)** · [live site](https://mavcui.github.io/Code-2-Video-Lab/) · <sub>Astro</sub><br/>
A searchable gallery of video made with code. Every entry links to its original source and says what the author left unstated.

<table>
  <tr>
    <td width="50%"><a href="https://github.com/MavCui/ASX-Investigation-Agent"><img src="./assets/covers/ASX-Investigation-Agent.webp" alt="ASX Investigation Agent: a magnifying glass over rock strata" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/MavCui/Agent-Skills-Hunter"><img src="./assets/covers/Agent-Skills-Hunter.webp" alt="Agent Skills Hunter: a ring of blue keys with one in coral" width="100%"></a></td>
  </tr>
  <tr>
    <td width="50%"><a href="https://github.com/MavCui/LLM-Personification-Eval"><img src="./assets/covers/LLM-Personification-Eval.webp" alt="PersonaBench: three masks tied with one ribbon" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/MavCui/nvidia-dpu-cybersec-defense-system"><img src="./assets/covers/nvidia-dpu-cybersec-defense-system.webp" alt="FengYu 风御: a folding screen holding back the wind" width="100%"></a></td>
  </tr>
  <tr>
    <td width="50%"><a href="https://github.com/MavCui/Auto-Evolution-Agent-Skills"><img src="./assets/covers/Auto-Evolution-Agent-Skills.webp" alt="Auto-Evolution: a nautilus shell with its newest chamber in coral" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/MavCui/Career-OS"><img src="./assets/covers/Career-OS.webp" alt="Career OS: a staircase of documents tied by a red ribbon" width="100%"></a></td>
  </tr>
</table>

## How I Build

- **Permissions follow the organization.** Agent memory has `LOCAL`, `TEAM` and `GLOBAL` scopes, so sharing is a decision, not a side effect. → [EnterOS memory architecture](https://github.com/EnterOS-AI/enter-os-core/blob/main/docs/architecture/memory.md)
- **The model selects; code decides what ships.** The reasoner picks from allowed assertion IDs, then deterministic checks cover timing, citations and confidence. → [ASX architecture](https://github.com/MavCui/ASX-Investigation-Agent/blob/main/docs/architecture.md)
- **The judge stays out of the game.** The model that scores a conversation takes no part in it. → [PersonaBench judge](https://github.com/MavCui/LLM-Personification-Eval/blob/main/backend/services/judge_service_v2.py)
- **An unrun test is reported as unrun.** Open release gates are published as `NOT_RUN`, next to the ones that passed. → [ASX release status](https://github.com/MavCui/ASX-Investigation-Agent/blob/main/docs/release-status.md)

## Experience

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/experience-dark.svg">
    <img src="./assets/experience-light.svg" alt="Eight roles from 2023 to now: ByteDance, Baidu, Xiaomi, TCL, SAS, and earlier work at China Merchants Group, China Mobile, Deloitte and BMW" width="100%">
  </picture>
</p>

<details>
<summary><b>Plain text version</b></summary>
<br/>

**ByteDance · Volcano Engine** — AI Solution Architect · <sub>2026.09 – now</sub>
Solution architecture for growth-stage AI companies, connecting LLM, video and world-model workloads with infrastructure and delivery requirements.

**Baidu · Overseas Innovation** — AI/ML Systems Architect, Medo.dev · <sub>2026.04 – 2026.09</sub>
Founding member of the overseas team; four regions in three months. Multi-model routing, tool orchestration, multi-agent workflows, end-to-end solution delivery.

**Xiaomi · Technology Committee** — AI Engineer, Product Architect · <sub>2025.11 – 2026.03</sub>
GUI agents, super-Xiaoai memory and proactive intelligence, across the first AIOS in China to schedule phone, AIoT, car and PC as one surface.

**TCL · Honghu AI Lab** — Applied AI Engineer, AiMe Robot OS · <sub>2025.07 – 2025.11</sub>
Personality-layer evaluation and interaction strategy for a companion robot: a nine-dimension experience framework plus automated LLM personality evaluation.

**SAS Institute · Sydney** — AI Product Owner, AMRSS · <sub>2025.02 – 2025.07</sub>
Australia's first AI credit-risk platform — feature engineering, model inference, decision policy and audit trails in one configurable chain. Deployed at five banks.

**China Merchants Group** — Data Scientist · <sub>2024</sub>

**China Mobile R&D** — AIGC imaging platform, Stable Diffusion and LoRA training · <sub>2024</sub>

**Deloitte Hong Kong** — Technology consulting · <sub>2024</sub>

**BMW China** — IT PMO, next-generation iX3 and 5 Series cockpit · <sub>2023 – 2024</sub>

</details>

## Recognition

**NVIDIA Hackathon** · three championships across two years · project owner<br/>
<sub>[FengYu 风御](https://github.com/MavCui/nvidia-dpu-cybersec-defense-system) — edge AI network security on BlueField DPUs, closing the loop from detection to autonomous defense. And an AI-native org platform for overseas enterprises: control plane, persistent workspace, RSI self-evolution.</sub>

**China International Innovation Competition 2025** · national gold · project owner<br/>
<sub>Neurowear (patent) — on-device multimodal brain-health management, taking it from a single hospital check to continuous daily observation. DenseFormer-MoE on wearable signals, with long-horizon trend tracking and expert review.</sub>

**China International Innovation Competition 2026** · Oceania champion · project owner<br/>
<sub>Synkora (patent) — the first compute–energy co-optimization model for AI factories. When to run a job, which site, which GPU, against power prices and delivery deadlines.</sub>

## AI & Engineering Stack

<table>
  <thead><tr><th align="left">Engineering Area</th><th align="left">Technologies &amp; Ecosystem</th></tr></thead>
  <tbody>
    <tr>
      <td width="210" valign="middle"><strong>Agent Architecture &amp; Infrastructure</strong></td>
      <td><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/stack/langgraph-color-dark.svg"><img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/langgraph-color.svg" alt="LangGraph" title="LangGraph" width="32" height="32" /></picture>
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/langchain-color.svg" alt="LangChain" title="LangChain" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/llamaindex-color.svg" alt="LlamaIndex" title="LlamaIndex" width="32" height="32" />
        &nbsp;
        <picture><source media="(prefers-color-scheme: dark)" srcset="./assets/stack/mcp-dark.svg"><img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/mcp.svg" alt="Model Context Protocol" title="Model Context Protocol" width="32" height="32" /></picture><br /><sub>LangGraph · LangChain · LlamaIndex · MCP · A2A</sub></td>
    </tr>
    <tr>
      <td width="210" valign="middle"><strong>LLM Engineering &amp; Serving</strong></td>
      <td><img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/PyTorch-Light.svg" alt="PyTorch" title="PyTorch" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/huggingface-color.svg" alt="Hugging Face" title="Hugging Face" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/vllm-color.svg" alt="vLLM" title="vLLM" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/nvidia-color.svg" alt="NVIDIA" title="NVIDIA" width="32" height="32" /><br /><sub>PyTorch · Hugging Face · vLLM · SGLang · LiteLLM · TensorRT-LLM</sub></td>
    </tr>
    <tr>
      <td width="210" valign="middle"><strong>Retrieval, Memory &amp; Evaluation</strong></td>
      <td><img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/PostgreSQL-Light.svg" alt="PostgreSQL" title="PostgreSQL" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/Redis-Light.svg" alt="Redis" title="Redis" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/Elasticsearch-Light.svg" alt="Elasticsearch" title="Elasticsearch" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/langfuse-color.svg" alt="Langfuse" title="Langfuse" width="32" height="32" /><br /><sub>PostgreSQL · pgvector · Redis · Qdrant · Langfuse · Ragas</sub></td>
    </tr>
    <tr>
      <td width="210" valign="middle"><strong>Cloud-Native AI Infrastructure</strong></td>
      <td><img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/AWS-Light.svg" alt="AWS" title="AWS" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/Azure-Light.svg" alt="Azure" title="Azure" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/GCP-Light.svg" alt="Google Cloud" title="Google Cloud" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/Docker.svg" alt="Docker" title="Docker" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/Kubernetes.svg" alt="Kubernetes" title="Kubernetes" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/volcengine-color.svg" alt="Volcano Engine" title="Volcano Engine" width="32" height="32" /><br /><sub>AWS · Azure · Google Cloud · Volcano Engine · Docker · Kubernetes</sub></td>
    </tr>
    <tr>
      <td width="210" valign="middle"><strong>Full-Stack Engineering</strong></td>
      <td><img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/Python-Light.svg" alt="Python" title="Python" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/TypeScript.svg" alt="TypeScript" title="TypeScript" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/GoLang.svg" alt="Go" title="Go" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/React-Light.svg" alt="React" title="React" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/NextJS-Light.svg" alt="Next.js" title="Next.js" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/FastAPI.svg" alt="FastAPI" title="FastAPI" width="32" height="32" /><br /><sub>Python · TypeScript · Go · React · Next.js · FastAPI</sub></td>
    </tr>
  </tbody>
</table>

<details>
  <summary>More engineering tools</summary>

<table>
  <thead><tr><th align="left">Engineering Area</th><th align="left">Technologies &amp; Ecosystem</th></tr></thead>
  <tbody>
    <tr>
      <td width="210" valign="middle"><strong>Post-Training &amp; Agent RL</strong></td>
      <td><img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/huggingface-color.svg" alt="Hugging Face Transformers, PEFT and TRL" title="Hugging Face Transformers, PEFT and TRL" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/PyTorch-Light.svg" alt="PyTorch" title="PyTorch" width="32" height="32" /><br /><sub>Transformers · PEFT · TRL · verl · Ray</sub></td>
    </tr>
    <tr>
      <td width="210" valign="middle"><strong>iOS &amp; On-Device Intelligence</strong></td>
      <td><img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/Swift.svg" alt="Swift" title="Swift" width="32" height="32" />
        &nbsp;
        <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/xcode/xcode-original.svg" alt="Xcode" title="Xcode" width="32" height="32" />
        &nbsp;
        <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/apple/apple-original.svg" alt="Apple platform development" title="Apple platform development" width="32" height="32" /><br /><sub>Swift · SwiftUI · Xcode · Core ML · Foundation Models · MLX</sub></td>
    </tr>
    <tr>
      <td width="210" valign="middle"><strong>Data &amp; Developer Tools</strong></td>
      <td><img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/MySQL-Light.svg" alt="MySQL" title="MySQL" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/Git.svg" alt="Git" title="Git" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/GithubActions-Light.svg" alt="GitHub Actions" title="GitHub Actions" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/Linux-Light.svg" alt="Linux" title="Linux" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/Figma-Light.svg" alt="Figma" title="Figma" width="32" height="32" /><br /><sub>MySQL · Git · GitHub Actions · Linux · Figma</sub></td>
    </tr>
    <tr>
      <td width="210" valign="middle"><strong>Models &amp; APIs</strong></td>
      <td><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/stack/openai-dark.svg"><img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/openai.svg" alt="OpenAI" title="OpenAI" width="32" height="32" /></picture>
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/claude-color.svg" alt="Claude" title="Claude" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/gemini-color.svg" alt="Gemini" title="Gemini" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/doubao-color.svg" alt="Doubao" title="Doubao" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/deepseek-color.svg" alt="DeepSeek" title="DeepSeek" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/qwen-color.svg" alt="Qwen" title="Qwen" width="32" height="32" /><br /><sub>OpenAI · Claude · Gemini · Doubao · DeepSeek · Qwen</sub></td>
    </tr>
  </tbody>
</table>

</details>

## Certifications

<p align="center"><sub>42+ CERTIFICATIONS &#183; 10 CREDENTIALS SHOWN</sub></p>

<p align="center">
  <a href="https://www.credly.com/badges/0bf82303-a281-44e8-9949-b8f3bdcd7652" title="Google Cloud Professional Cloud Architect"><img src="assets/certifications/google-cloud-professional-cloud-architect.png" alt="Google Cloud Professional Cloud Architect" height="56" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://cloud.google.com/learn/certification/generative-ai-leader" title="Google Cloud Generative AI Leader"><img src="assets/certifications/google-cloud-generative-ai-leader.png" alt="Google Cloud Generative AI Leader" height="56" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://aws.amazon.com/certification/certified-solutions-architect-professional/" title="AWS Solutions Architect – Professional"><img src="assets/certifications/aws-solutions-architect-professional.png" alt="AWS Solutions Architect – Professional" height="56" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://www.credly.com/org/amazon-web-services/badge/aws-certified-generative-ai-developer-professional" title="AWS Generative AI Developer – Professional"><img src="assets/certifications/aws-generative-ai-developer-professional.png" alt="AWS Generative AI Developer – Professional" height="56" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://learn.microsoft.com/en-us/credentials/certifications/azure-solutions-architect/" title="Azure Solutions Architect Expert"><img src="assets/certifications/microsoft-certified-expert.png" alt="Azure Solutions Architect Expert" height="56" /></a>
  <br /><br />
  <a href="https://learn.microsoft.com/en-us/credentials/certifications/agentic-ai-business-solutions-architect/" title="Agentic AI Business Solutions Architect"><img src="assets/certifications/microsoft-certified-expert.png" alt="Agentic AI Business Solutions Architect" height="56" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://catalog-education.oracle.com/pls/certview/sharebadge?id=CD561B46B6BDA6ACFEE3F44D8D0CC3CA17CAF5CB6CFE302F0C1E78F8FED0C97B" title="Oracle AI Vector Search Professional"><img src="assets/certifications/oracle-ai-vector-search-professional.png" alt="Oracle AI Vector Search Professional" height="56" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://catalog-education.oracle.com/ords/certview/sharebadge?id=5E1855F0901E4D914D7BECD9A6EF010C590A44DA3DD06287A897E07387959543" title="Oracle OCI Generative AI Professional"><img src="assets/certifications/oracle-oci-generative-ai-professional.png" alt="Oracle OCI Generative AI Professional" height="56" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://catalog-education.oracle.com/ords/certview/sharebadge?id=F530E94063215B5BAE0DC8B734FB252C72DAC4B9A8641E5509B89D8D4BA8C129" title="Oracle MySQL 8.0 Database Administrator Professional"><img src="assets/certifications/oracle-mysql8-database-administrator-professional.png" alt="Oracle MySQL 8.0 Database Administrator Professional" height="56" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://www.credly.com/badges/a4c75712-78bc-4398-ac6d-990e426ee520" title="NVIDIA Certified Professional: Gen AI LLMs"><img src="assets/certifications/nvidia-certified-professional-gen-ai-llms.png" alt="NVIDIA Certified Professional: Gen AI LLMs" height="56" /></a>
</p>

<details>
  <summary>View credential details</summary>

- [Google Cloud Professional Cloud Architect](https://www.credly.com/badges/0bf82303-a281-44e8-9949-b8f3bdcd7652)
- [Google Cloud Generative AI Leader](https://cloud.google.com/learn/certification/generative-ai-leader)
- [AWS Solutions Architect – Professional](https://aws.amazon.com/certification/certified-solutions-architect-professional/)
- [AWS Generative AI Developer – Professional](https://www.credly.com/org/amazon-web-services/badge/aws-certified-generative-ai-developer-professional)
- [Azure Solutions Architect Expert](https://learn.microsoft.com/en-us/credentials/certifications/azure-solutions-architect/)
- [Agentic AI Business Solutions Architect](https://learn.microsoft.com/en-us/credentials/certifications/agentic-ai-business-solutions-architect/)
- [Oracle AI Vector Search Professional](https://catalog-education.oracle.com/pls/certview/sharebadge?id=CD561B46B6BDA6ACFEE3F44D8D0CC3CA17CAF5CB6CFE302F0C1E78F8FED0C97B)
- [Oracle OCI Generative AI Professional](https://catalog-education.oracle.com/ords/certview/sharebadge?id=5E1855F0901E4D914D7BECD9A6EF010C590A44DA3DD06287A897E07387959543)
- [Oracle MySQL 8.0 Database Administrator Professional](https://catalog-education.oracle.com/ords/certview/sharebadge?id=F530E94063215B5BAE0DC8B734FB252C72DAC4B9A8641E5509B89D8D4BA8C129)
- [NVIDIA Certified Professional: Gen AI LLMs](https://www.credly.com/badges/a4c75712-78bc-4398-ac6d-990e426ee520)

</details>

## Education & Community

**UNSW Sydney** · Bachelor of Computer Science · <sub>2023 – 2026</sub> · Excellence Scholarship<br/>
President, Google Developer Group UNSW · Founder & Executive President, UCS

## More Repositories

<details>
<summary><b>Agent skills, applied AI and earlier builds</b></summary>
<br/>

| Repository | What it does |
|---|---|
| **Agent skills** | |
| [Auto-Evolution-Agent-Skills](https://github.com/MavCui/Auto-Evolution-Agent-Skills) | Records what an agent learned and turns repeated patterns into skills |
| [Agent-Skill-Crafter](https://github.com/MavCui/Agent-Skill-Crafter) | Designs a skill's scope, workflow and gates before writing it |
| [LLM-Eval-Doc-Skill](https://github.com/MavCui/LLM-Eval-Doc-Skill) | Evaluation plans and evidence audits for model decisions |
| [Career-OS](https://github.com/MavCui/Career-OS) | Career preparation where every claim stays tied to evidence |
| [Awesome-Blog](https://github.com/MavCui/Awesome-Blog) | Technical posts and research reports with citation checks |
| [Awesome-VC](https://github.com/MavCui/Awesome-VC) | Deal-flow radar and diligence skills for early-stage investing |
| [Super-Article](https://github.com/MavCui/Super-Article) | WeChat article workflow, from research to draft box |
| [Blog-Color-Skill](https://github.com/MavCui/Blog-Color-Skill) | Turns an article into an editorial cover |
| [ppt-skill-gallary](https://github.com/MavCui/ppt-skill-gallary) | Presentation skills with HTML, PDF and PNG output |
| **Applied AI** | |
| [CircuitMind.AI](https://github.com/MavCui/CircuitMind.AI) | Hand-drawn sketch to circuit design with Gemini · [demo](https://circuitmind-ai.vercel.app) |
| [weekly.ai](https://github.com/MavCui/weekly.ai) | AI product radar with written scoring rules · [demo](https://weekly-ai-hub.vercel.app) |
| [AutoCliper.AI](https://github.com/MavCui/AutoCliper.AI) | Long interviews to short clips with Chinese subtitles |
| [Hackathon-Auto-Judge](https://github.com/MavCui/Hackathon-Auto-Judge) | Scores hackathon repositories with written reasons |
| [Raddit-Market-Radar](https://github.com/MavCui/Raddit-Market-Radar) | Finds sales and product leads in Reddit discussions |
| [Tentacle.AI](https://github.com/MavCui/Tentacle.AI) | X growth agent prototype that shows its reasoning and drafts before posting |
| **Team projects and prototypes** | |
| [Starfire-AgentTeam](https://github.com/MavCui/Starfire-AgentTeam) | Control plane for agent teams with mixed runtimes |
| [SkinTech](https://github.com/MavCui/SkinTech-MultiAgent-Intelligent-Skin-Analysis-System) | Skin-analysis prototype with a talking digital human |
| [au-mortgage-riskassess-pro](https://github.com/MavCui/au-mortgage-riskassess-pro) | Mortgage risk scorecard prototype for Australia |
| [AlphaGuard](https://github.com/MavCui/AlphaGuard-AI-Stock-Prediction-System) | Plain-language trading rules with risk limits |

</details>

---

<p align="center">
  <a href="https://www.linkedin.com/in/maverickcui"><img alt="LinkedIn" src="https://img.shields.io/badge/-maverickcui-1F5C3A?style=flat-square&logo=linkedin&logoColor=white"></a>
  <a href="https://www.enteros.ai"><img alt="EnterOS" src="https://img.shields.io/badge/-enteros.ai-1F5C3A?style=flat-square"></a>
</p>

<p align="center"><sub>WeChat · <code>-MrCui-</code> — bring a question, or just come say hi.</sub></p>
