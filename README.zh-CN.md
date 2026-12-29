<p align="center">
  <img src="./assets/cover-zh.webp" alt="Maverick Cui，字节跳动 AI 解决方案架构师：一座拱门，拱心石是红色" width="100%">
</p>

<p align="right"><a href="./README.md">English</a> · <b>简体中文</b></p>

**字节跳动 AI 解决方案架构师。** 此前创业。

2023 年以来，我一直在做 AI 里不起眼的那一半：Agent 运行时、端侧记忆、风险决策，先后在百度、小米和 SAS。自己的创业项目进入过 Antler 等顶级加速器。

结论一直没变：难的从来不是模型，而是模型周围的一切。现在我为成长期 AI 公司做的就是这部分，覆盖 LLM、视频和世界模型负载，从 demo 一直到部署上线。

---

## 代表项目

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/system-map-zh-dark.svg">
    <img src="./assets/system-map-zh-light.svg" alt="五个层次及对应项目：控制平面 EnterOS，技能与运行时 Agent-Skills-Hunter 和 Auto-Evolution，证据 ASX Investigation Agent，评测 PersonaBench 和 LLM-Eval-Doc-Skill，边缘与芯片 风御" width="100%">
  </picture>
</p>

**[EnterOS](https://github.com/EnterOS-AI/enter-os-core)** · 联合创始人，与 Hongming Wang 共同创立 · <sub>Go · Next.js · Python</sub><br/>
面向 Agent 团队的操作系统。Claude Code、Codex、Hermes 和 OpenClaw 运行在同一套工作区契约之后，委派、审批和记忆权限都由组织架构决定。源码以 BSL 1.1 许可开放。

**[ASX Investigation Agent](https://github.com/MavCui/ASX-Investigation-Agent)** · <sub>Python · FastAPI · React · Gemini</sub><br/>
解释澳股的异常波动。原始材料先按 SHA-256 冻结，再交给模型阅读；每条对外结论都必须对应到其中一份。证据不足时，它会弃答。

**[Agent-Skills-Hunter](https://github.com/MavCui/Agent-Skills-Hunter)** · ![stars](https://img.shields.io/github/stars/MavCui/Agent-Skills-Hunter?style=flat-square&label=stars&color=1F5C3A)<br/>
一个仓库收录 47 个 Agent Skill，并提供 CLI，可以按 IDE 单独启用或停用。每个 Skill 的结构都由 CI 校验。

**[PersonaBench](https://github.com/MavCui/LLM-Personification-Eval)** · <sub>Python · FastAPI · React</sub><br/>
检验陪伴类模型是真的记得用户，还是只是听起来记得。用户、被测模型和裁判由三个独立模型担任，最终给出一个记忆指数，并附上证据。

**[风御 FengYu](https://github.com/MavCui/nvidia-dpu-cybersec-defense-system)** · 2025 NVIDIA DPU 黑客松冠军，与 Zeke、Yan Yang 合作 · <sub>PyTorch · Flask · DOCA</sub><br/>
为 BlueField DPU 设计的网络防御系统。规则与 LSTM 共同为流量打分，再据此选择防御策略。公开演示使用模拟遥测数据，没有硬件也能运行。

**[Code-2-Video-Lab](https://github.com/MavCui/Code-2-Video-Lab)** · [在线站点](https://mavcui.github.io/Code-2-Video-Lab/) · <sub>Astro</sub><br/>
可检索的代码生成视频展厅。每个条目都能回到原始来源，作者没有说明的部分也会标出来。

<table>
  <tr>
    <td width="50%"><a href="https://github.com/MavCui/ASX-Investigation-Agent"><img src="./assets/covers/ASX-Investigation-Agent.webp" alt="ASX Investigation Agent: a magnifying glass over rock strata" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/MavCui/Agent-Skills-Hunter"><img src="./assets/covers/Agent-Skills-Hunter-zh.webp" alt="Agent Skills Hunter：一串蓝色钥匙，其中一把是珊瑚色" width="100%"></a></td>
  </tr>
  <tr>
    <td width="50%"><a href="https://github.com/MavCui/LLM-Personification-Eval"><img src="./assets/covers/LLM-Personification-Eval-zh.webp" alt="PersonaBench：一条缎带系住的三张面具" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/MavCui/nvidia-dpu-cybersec-defense-system"><img src="./assets/covers/nvidia-dpu-cybersec-defense-system.webp" alt="FengYu 风御: a folding screen holding back the wind" width="100%"></a></td>
  </tr>
  <tr>
    <td width="50%"><a href="https://github.com/MavCui/Auto-Evolution-Agent-Skills"><img src="./assets/covers/Auto-Evolution-Agent-Skills-zh.webp" alt="Auto-Evolution：鹦鹉螺，最新的一格是珊瑚色" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/MavCui/Career-OS"><img src="./assets/covers/Career-OS-zh.webp" alt="Career OS：红丝带串起的文件阶梯" width="100%"></a></td>
  </tr>
</table>

## 我怎么做工程

- **权限跟着组织走。** Agent 记忆分为 `LOCAL`、`TEAM`、`GLOBAL` 三级，共享必须是明确的决定。→ [EnterOS 记忆架构](https://github.com/EnterOS-AI/enter-os-core/blob/main/docs/architecture/memory.md)
- **模型负责选择，代码决定能否发布。** 推理模型只能从允许的断言 ID 中选择，随后由确定性检查核对时间、引用和置信度。→ [ASX 架构文档](https://github.com/MavCui/ASX-Investigation-Agent/blob/main/docs/architecture.md)
- **裁判不下场。** 给对话打分的模型不参与对话。→ [PersonaBench 裁判服务](https://github.com/MavCui/LLM-Personification-Eval/blob/main/backend/services/judge_service_v2.py)
- **没跑的测试就写没跑。** 尚未完成的发布门禁标为 `NOT_RUN`，和已通过的项目列在一起。→ [ASX 发布状态](https://github.com/MavCui/ASX-Investigation-Agent/blob/main/docs/release-status.md)

## 工作经历

| 时间 | 公司 | 角色与工作 |
|---|---|---|
| 2026.09 – 至今 | **字节跳动 · 火山引擎** | AI 解决方案架构师。面向成长期 AI 公司的方案架构，覆盖 LLM、视频和世界模型负载 |
| 2026.04 – 2026.09 | **百度 · 海外创新** | AI/ML 系统架构师，Medo.dev。海外团队创始成员，三个月进入四个区域；负责多模型路由、工具编排和多 Agent 工作流 |
| 2025.11 – 2026.03 | **小米 · 技术委员会** | AI 工程师、产品架构师。国内首个统一调度手机、AIoT、汽车和 PC 的 AIOS；负责 GUI Agent、超级小爱记忆与主动智能 |
| 2025.07 – 2025.11 | **TCL · 鸿鹄 AI 实验室** | 应用 AI 工程师，AiMe 机器人 OS。陪伴机器人的九维体验框架与自动化人格评测 |
| 2025.02 – 2025.07 | **SAS · 悉尼** | AI 产品负责人，AMRSS。澳大利亚首个 AI 信贷风险平台，已在五家银行部署 |
| 2024 | 招商局集团 | 数据科学家 |
| 2024 | 中国移动研发 | AIGC 图像平台，Stable Diffusion 与 LoRA 训练 |
| 2024 | 德勤香港 | 技术咨询 |
| 2023 – 2024 | 宝马中国 | IT PMO，新一代 iX3 与 5 系座舱 |

## 奖项

**NVIDIA 黑客松** · 两年三次冠军 · 项目负责人<br/>
<sub>[风御](https://github.com/MavCui/nvidia-dpu-cybersec-defense-system)：基于 BlueField DPU 的边缘 AI 网络安全，从检测到自主防御形成闭环。以及面向出海企业的 AI 原生组织平台：控制平面、持久工作区与 RSI 自进化。</sub>

**中国国际大学生创新大赛 2025** · 全国金奖 · 项目负责人<br/>
<sub>Neurowear（专利）：端侧多模态脑健康管理，把单次医院检查变成日常连续观察。DenseFormer-MoE 处理可穿戴信号，并支持长期趋势追踪与专家复核。</sub>

**中国国际大学生创新大赛 2026** · 大洋洲赛区冠军 · 项目负责人<br/>
<sub>Synkora（专利）：首个面向 AI 工厂的算力与能源协同优化模型。结合电价与交付期限，决定任务何时运行、在哪个站点、用哪块 GPU。</sub>

## 技术栈

<table>
  <thead><tr><th align="left">方向</th><th align="left">技术与生态</th></tr></thead>
  <tbody>
    <tr>
      <td width="210" valign="middle"><strong>Agent 架构与基础设施</strong></td>
      <td><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/stack/langgraph-color-dark.svg"><img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/langgraph-color.svg" alt="LangGraph" title="LangGraph" width="32" height="32" /></picture>
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/langchain-color.svg" alt="LangChain" title="LangChain" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/llamaindex-color.svg" alt="LlamaIndex" title="LlamaIndex" width="32" height="32" />
        &nbsp;
        <picture><source media="(prefers-color-scheme: dark)" srcset="./assets/stack/mcp-dark.svg"><img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/mcp.svg" alt="Model Context Protocol" title="Model Context Protocol" width="32" height="32" /></picture><br /><sub>LangGraph · LangChain · LlamaIndex · MCP · A2A</sub></td>
    </tr>
    <tr>
      <td width="210" valign="middle"><strong>LLM 工程与推理服务</strong></td>
      <td><img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/PyTorch-Light.svg" alt="PyTorch" title="PyTorch" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/huggingface-color.svg" alt="Hugging Face" title="Hugging Face" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/vllm-color.svg" alt="vLLM" title="vLLM" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/nvidia-color.svg" alt="NVIDIA" title="NVIDIA" width="32" height="32" /><br /><sub>PyTorch · Hugging Face · vLLM · SGLang · LiteLLM · TensorRT-LLM</sub></td>
    </tr>
    <tr>
      <td width="210" valign="middle"><strong>检索、记忆与评测</strong></td>
      <td><img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/PostgreSQL-Light.svg" alt="PostgreSQL" title="PostgreSQL" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/Redis-Light.svg" alt="Redis" title="Redis" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/Elasticsearch-Light.svg" alt="Elasticsearch" title="Elasticsearch" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/langfuse-color.svg" alt="Langfuse" title="Langfuse" width="32" height="32" /><br /><sub>PostgreSQL · pgvector · Redis · Qdrant · Langfuse · Ragas</sub></td>
    </tr>
    <tr>
      <td width="210" valign="middle"><strong>云原生 AI 基础设施</strong></td>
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
      <td width="210" valign="middle"><strong>全栈工程</strong></td>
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
  <summary>更多工具</summary>

<table>
  <thead><tr><th align="left">方向</th><th align="left">技术与生态</th></tr></thead>
  <tbody>
    <tr>
      <td width="210" valign="middle"><strong>后训练与 Agent RL</strong></td>
      <td><img src="https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/huggingface-color.svg" alt="Hugging Face Transformers, PEFT and TRL" title="Hugging Face Transformers, PEFT and TRL" width="32" height="32" />
        &nbsp;
        <img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/PyTorch-Light.svg" alt="PyTorch" title="PyTorch" width="32" height="32" /><br /><sub>Transformers · PEFT · TRL · verl · Ray</sub></td>
    </tr>
    <tr>
      <td width="210" valign="middle"><strong>iOS 与端侧智能</strong></td>
      <td><img src="https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/Swift.svg" alt="Swift" title="Swift" width="32" height="32" />
        &nbsp;
        <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/xcode/xcode-original.svg" alt="Xcode" title="Xcode" width="32" height="32" />
        &nbsp;
        <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/apple/apple-original.svg" alt="Apple platform development" title="Apple platform development" width="32" height="32" /><br /><sub>Swift · SwiftUI · Xcode · Core ML · Foundation Models · MLX</sub></td>
    </tr>
    <tr>
      <td width="210" valign="middle"><strong>数据与开发工具</strong></td>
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
      <td width="210" valign="middle"><strong>模型与 API</strong></td>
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

## 专业认证

<p align="center"><sub>共 42+ 项认证 &#183; 展示其中 10 项</sub></p>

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
  <summary>查看认证明细</summary>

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

## 教育与社区

**新南威尔士大学（UNSW Sydney）** · 计算机科学学士 · <sub>2023 – 2026</sub> · 卓越奖学金<br/>
UNSW Google Developer Group 主席 · UCS 创始人兼执行主席

其余仓库见[英文版完整索引](./README.md#more-repositories)。

---

<p align="center">
  <a href="https://www.linkedin.com/in/maverickcui"><img alt="LinkedIn" src="https://img.shields.io/badge/-maverickcui-1F5C3A?style=flat-square&logo=linkedin&logoColor=white"></a>
  <a href="https://www.enteros.ai"><img alt="EnterOS" src="https://img.shields.io/badge/-enteros.ai-1F5C3A?style=flat-square"></a>
</p>

<p align="center"><sub>微信 · <code>-MrCui-</code>，带着问题来，或者只是打个招呼。</sub></p>
