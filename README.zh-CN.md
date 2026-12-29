<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-zh-dark.svg">
    <img src="./assets/hero-zh-light.svg" alt="Maverick Cui，字节跳动 AI 解决方案架构师。做难事必有所得" width="100%">
  </picture>
</p>

<p align="right"><a href="./README.md">English</a> · <b>简体中文</b></p>

**字节跳动 AI 解决方案架构师**，专注大模型与 Agent 系统从原型到生产的架构设计与工程落地。

目前服务成长期 AI 公司，覆盖 LLM、视频与世界模型负载。此前在百度、小米和 SAS 从事 Agent 运行时、端侧记忆与风险决策系统；创业项目曾进入 Antler 等顶级加速器。

> 决定 AI 能否进入生产的，往往不是模型，而是模型之外的系统。

---

## 代表项目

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

## 架构原则

- **权限与组织对齐**：Agent 记忆按 `LOCAL`、`TEAM`、`GLOBAL` 分级，共享须经明确授权。[EnterOS 记忆架构](https://github.com/EnterOS-AI/enter-os-core/blob/main/docs/architecture/memory.md)
- **模型推理，规则裁决**：模型只在允许范围内选择，时间、引用与置信度由确定性检查把关。[ASX 架构](https://github.com/MavCui/ASX-Investigation-Agent/blob/main/docs/architecture.md)
- **评测独立于生成**：评分模型不参与被评测的对话。[PersonaBench 评测服务](https://github.com/MavCui/LLM-Personification-Eval/blob/main/backend/services/judge_service_v2.py)
- **发布状态可审计**：未执行的发布门禁与已通过项一并公开。[ASX 发布状态](https://github.com/MavCui/ASX-Investigation-Agent/blob/main/docs/release-status.md)

## 职业经历

**字节跳动 · 火山引擎**　AI 解决方案架构师　<sub>2026.09 – 至今</sub><br/>
面向成长期 AI 公司的 LLM、视频与世界模型方案架构。

**百度 · 海外创新**　AI/ML 系统架构师，Medo.dev　<sub>2026.04 – 2026.09</sub><br/>
海外团队创始成员，三个月进入四个区域；负责多模型路由、工具编排与多 Agent 工作流。

**小米 · 技术委员会**　AI 工程师、产品架构师　<sub>2025.11 – 2026.03</sub><br/>
国内首个统一调度手机、AIoT、汽车与 PC 的 AIOS；负责 GUI Agent、超级小爱记忆与主动智能。

**TCL · 鸿鹄 AI 实验室**　应用 AI 工程师　<sub>2025.07 – 2025.11</sub><br/>
AiMe 机器人 OS，陪伴机器人九维体验框架与自动化人格评测。

**SAS · 悉尼**　AI 产品负责人，AMRSS　<sub>2025.02 – 2025.07</sub><br/>
澳大利亚首个 AI 信贷风险平台，已在五家银行部署。

<sub>更早：招商局集团 · 中国移动研发 · 德勤香港 · 宝马中国（2023 – 2024）</sub>

## 荣誉

- **NVIDIA 黑客松**：两年三次冠军，项目负责人。代表作[风御](https://github.com/MavCui/nvidia-dpu-cybersec-defense-system)，基于 BlueField DPU 的边缘 AI 网络安全系统。
- **中国国际大学生创新大赛 2025**：全国金奖，项目负责人。Neurowear（专利），端侧多模态脑健康管理。
- **中国国际大学生创新大赛 2026**：大洋洲赛区冠军，项目负责人。Synkora（专利），面向 AI 工厂的算力与能源协同优化模型。

## 技术领域

- **Agent 架构**：LangGraph · LangChain · LlamaIndex · MCP · A2A
- **推理与后训练**：PyTorch · vLLM · SGLang · TensorRT-LLM · TRL · verl · Ray
- **检索、记忆与评测**：PostgreSQL / pgvector · Redis · Qdrant · Langfuse · Ragas
- **云与基础设施**：火山引擎 · AWS · Azure · Google Cloud · Docker · Kubernetes
- **全栈与端侧**：Python · TypeScript · Go · React / Next.js · FastAPI · Swift · Core ML · MLX

## 专业认证

<p align="center"><sub>42+ 项云与 AI 认证 &#183; 以下为其中 10 项</sub></p>

<p align="center">
  <a href="https://www.credly.com/badges/0bf82303-a281-44e8-9949-b8f3bdcd7652" title="Google Cloud Professional Cloud Architect"><img src="assets/certifications/google-cloud-professional-cloud-architect.png" alt="Google Cloud Professional Cloud Architect" width="72" height="72" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://cloud.google.com/learn/certification/generative-ai-leader" title="Google Cloud Generative AI Leader"><img src="assets/certifications/google-cloud-generative-ai-leader.png" alt="Google Cloud Generative AI Leader" width="72" height="72" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://aws.amazon.com/certification/certified-solutions-architect-professional/" title="AWS Solutions Architect – Professional"><img src="assets/certifications/aws-solutions-architect-professional.png" alt="AWS Solutions Architect – Professional" width="72" height="72" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://www.credly.com/org/amazon-web-services/badge/aws-certified-generative-ai-developer-professional" title="AWS Generative AI Developer – Professional"><img src="assets/certifications/aws-generative-ai-developer-professional.png" alt="AWS Generative AI Developer – Professional" width="72" height="72" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://learn.microsoft.com/en-us/credentials/certifications/azure-solutions-architect/" title="Azure Solutions Architect Expert"><img src="assets/certifications/microsoft-certified-expert.png" alt="Azure Solutions Architect Expert" width="72" height="72" /></a>
  <br /><br />
  <a href="https://learn.microsoft.com/en-us/credentials/certifications/agentic-ai-business-solutions-architect/" title="Agentic AI Business Solutions Architect"><img src="assets/certifications/microsoft-certified-expert.png" alt="Agentic AI Business Solutions Architect" width="72" height="72" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://catalog-education.oracle.com/pls/certview/sharebadge?id=CD561B46B6BDA6ACFEE3F44D8D0CC3CA17CAF5CB6CFE302F0C1E78F8FED0C97B" title="Oracle AI Vector Search Professional"><img src="assets/certifications/oracle-ai-vector-search-professional.png" alt="Oracle AI Vector Search Professional" width="72" height="72" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://catalog-education.oracle.com/ords/certview/sharebadge?id=5E1855F0901E4D914D7BECD9A6EF010C590A44DA3DD06287A897E07387959543" title="Oracle OCI Generative AI Professional"><img src="assets/certifications/oracle-oci-generative-ai-professional.png" alt="Oracle OCI Generative AI Professional" width="72" height="72" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://catalog-education.oracle.com/ords/certview/sharebadge?id=F530E94063215B5BAE0DC8B734FB252C72DAC4B9A8641E5509B89D8D4BA8C129" title="Oracle MySQL 8.0 Database Administrator Professional"><img src="assets/certifications/oracle-mysql8-database-administrator-professional.png" alt="Oracle MySQL 8.0 Database Administrator Professional" width="72" height="72" /></a>&nbsp;&nbsp;&nbsp;
  <a href="https://www.credly.com/badges/a4c75712-78bc-4398-ac6d-990e426ee520" title="NVIDIA Certified Professional: Gen AI LLMs"><img src="assets/certifications/nvidia-certified-professional-gen-ai-llms.png" alt="NVIDIA Certified Professional: Gen AI LLMs" width="72" height="72" /></a>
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

<p align="center"><sub>微信 · <code>-MrCui-</code>　欢迎交流 AI 架构与合作</sub></p>
