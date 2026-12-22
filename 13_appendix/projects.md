## 开源项目与平台清单

本清单汇总正文提及的开源项目、商业平台与标准协议，供选型时索引。**本表除注明者外为 2026 年年中口径。智能体生态迭代极快，星标数、版本号、产品线乃至项目本身半年后都可能变化，使用前请以官方页面为准。** 未列链接的条目请自行检索核实。

### 开源框架与开发工具

正文详见[第 6.1 节 开源框架图谱](../06_ecosystem/6.1_opensource.md)与[第 5.3 节 RAG](../05_agent_tech/5.3_rag.md)。开源框架预先解决工具调用、状态管理、多智能体协作等通用工程问题。选定一个框架，往往同时选定了人才画像、生态依赖与后续维护成本。

| 名称 | 类型 | 一句话定位 | 适用场景 | 链接 |
|---|---|---|---|---|
| LangChain / LangGraph | 开源框架 | 企业采用较多的组合：LangChain 提供大模型应用通用组件，LangGraph 专注智能体编排，长于持久化状态管理与人在环中的审批 | 有专职研发、要上生产环境的团队 | [GitHub](https://github.com/langchain-ai/langgraph)｜[官网](https://www.langchain.com) |
| CrewAI | 开源框架 | 以“角色班组”为范式的多智能体协作框架，隐喻贴近管理直觉、上手快 | 快速验证多角色分工的场景 | [GitHub](https://github.com/crewAIInc/crewAI)｜[官网](https://www.crewai.com) |
| Microsoft Agent Framework | 开源框架 | AutoGen 与 Semantic Kernel 合流后的微软系智能体框架，2026 年 4 月发布 1.0 | 已用微软技术栈的企业（.NET 或 Python） | [GitHub](https://github.com/microsoft/agent-framework)｜[文档](https://learn.microsoft.com/en-us/agent-framework/overview/) |
| OpenAI Agents SDK | 开源框架 | 轻量智能体框架，内建交接、护栏与追踪，与 OpenAI 模型及工具链衔接最顺 | 已锁定 OpenAI 系模型的团队 | [GitHub](https://github.com/openai/openai-agents-python)｜[文档](https://openai.github.io/openai-agents-python/) |
| Dify | 开源框架（低代码） | 国产开源可视化低代码平台：模型接入、RAG、工作流做成拖拽画布，GitHub 星标超 15 万；商用前须核对许可证的附加条件 | 业务部门做原型与轻量应用 | [GitHub](https://github.com/langgenius/dify)｜[官网](https://dify.ai) |
| Coze Studio | 开源框架（低代码） | 字节扣子平台核心引擎，2025 年 7 月以 Apache 2.0 协议开源 | 零代码搭建与插件生态（商业侧见下表“扣子”） | [GitHub](https://github.com/coze-dev/coze-studio) |
| LlamaIndex | 开源框架 | 专注数据接入与检索 | RAG 的数据侧工程 | [GitHub](https://github.com/run-llama/llama_index) |
| Google ADK | 开源框架 | Google 的智能体开发套件，贴 Google 模型生态 | Google 云生态团队 | [GitHub](https://github.com/google/adk-python) |
| Claude Agent SDK | 开源框架 | Anthropic 的智能体开发套件，贴 Claude 模型生态 | Anthropic 系模型团队 | [GitHub](https://github.com/anthropics/claude-agent-sdk-python) |
| GraphRAG | 开源框架（检索） | 微软 2024 年开源，把文档抽取成知识图谱，能回答跨文档关联与全局概览类问题 | 知识关联复杂的场景；构建与维护成本明显更高 | [文档](https://microsoft.github.io/graphrag/) |

### 商业智能体平台

正文详见[第 6.2 节 商业平台格局](../06_ecosystem/6.2_platforms.md)。选择逻辑是**跟着现有系统栈走**：先问“我的数据和员工在哪里”，再问“哪家平台演示效果好”；同时把计费口径与放量后的价格阶梯在试点前问清。

| 名称 | 类型 | 一句话定位 | 适用场景 | 链接 |
|---|---|---|---|---|
| Salesforce Agentforce | 商业平台 | CRM 原生智能体，直接长在客户数据与销售、服务流程之上 | 客户数据沉在 Salesforce 的企业；销售、客服流程自动化 | [官网](https://www.salesforce.com/agentforce/) |
| Microsoft Copilot Studio | 商业平台 | 依托 M365 生态的低代码智能体构建，直接部署进 Teams、Outlook；专业开发走 Microsoft Foundry（原 Azure AI Foundry） | 办公在微软系的企业；员工助手、办公协同 | [官网](https://www.microsoft.com/en-us/microsoft-365-copilot/microsoft-copilot-studio) |
| Google Gemini Enterprise | 商业平台 | 统一入口加智能体编排，配套的开发平台由 Vertex AI 于 2026 年 4 月演进为 Gemini Enterprise Agent Platform，现已[更名 Gemini platform](https://docs.cloud.google.com/gemini/platform/name-changes)；力推 A2A 协议 | Google Cloud / Workspace 生态；跨系统编排 | [官网](https://cloud.google.com/gemini-enterprise) |
| AWS Bedrock AgentCore | 商业平台 | 基础设施中立的托管运行时：“自带框架、自带模型、自带协议”，配安全、记忆与可观测能力 | 技术自主性强、多云多模型并存的组织 | [官网](https://aws.amazon.com/bedrock/agentcore/) |
| 阿里云百炼 | 商业平台 | 一站式模型服务与智能体开发平台，依托通义系模型，企业级集成能力较全 | 国内企业级应用开发 | [官网](https://www.aliyun.com/product/bailian) |
| 字节扣子（Coze） | 商业平台 | 零代码搭建与插件生态见长，核心引擎已开源；据[媒体转述的公告](https://tech.ifeng.com/c/8xmo4I7aWVN)，企业标准版、旗舰版自 2026 年 11 月 30 日起暂停向新客户销售，2027 年底下线，在火山引擎购买的旧版套餐 2026 年底即下线 | 轻量应用、面客分发 | [官网](https://www.coze.cn) |
| 百度千帆 | 商业平台 | 覆盖模型开发到应用搭建的全流程平台，依托文心系模型 | 国内企业级应用开发 | [官网](https://cloud.baidu.com/product-s/qianfan_home) |
| 腾讯云智能体开发平台（ADP） | 商业平台 | 智能体搭建、知识库与多渠道发布；面向轻量创作的腾讯元器已于 2026 年 11 月 9 日[停止服务](https://yuanqi.tencent.com/cl/service-discontinuation)，官方引导用户迁移至此 | 国内企业级应用开发 | [官网](https://cloud.tencent.com/product/adp) |
| SAP Joule / ServiceNow AI Agents 等 | 商业平台（SaaS 内嵌） | SaaS 产品原地长出的智能体能力，国内用友、金蝶等 ERP 与财务软件同样在版本升级中内嵌 | 采购独立 AI 产品前，先盘点现有软件供应商的智能体路线图，避免重复付费 | —（见各自产品页） |

### 协议与标准

正文详见[第 5.5 节 MCP 与 A2A](../05_agent_tech/5.5_mcp_a2a.md)与[第 5.6 节 安全边界](../05_agent_tech/5.6_security.md)。选型清单应加一问：是否原生支持 MCP（以及 A2A）？不支持开放协议的平台，要按更高的退出成本折价评估。

| 名称 | 类型 | 一句话定位 | 适用场景 | 链接 |
|---|---|---|---|---|
| MCP（Model Context Protocol） | 协议标准 | 智能体连接工具与数据源的标准接口（“AI 应用的 USB-C”），Anthropic 2024 年 11 月开源，2025 年 12 月捐赠给 Linux 基金会旗下智能体 AI 基金会；截至 2026 年年中已是业界事实标准 | 纵向“接能力”：智能体接入企业系统与数据 | [发布公告](https://www.anthropic.com/news/model-context-protocol)｜[捐赠公告](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation) |
| A2A（Agent2Agent） | 协议标准 | 智能体间发现、委托任务与跟踪进度的协作协议，Google 2025 年 4 月发布、同年 6 月捐赠 Linux 基金会；已超 150 家组织参与；规范已发布 v1.0（2026-03）并更新至 v1.0.1（2026-05），但跨企业协作的实际案例仍少于 MCP | 横向“做协作”：跨厂商、跨框架的多智能体协作 | [发布公告](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/)｜[基金会公告](https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents)｜[一周年进展](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year) |
| OWASP《LLM 应用十大风险》 | 安全标准 | LLM 应用安全风险权威清单，提示注入连续三版居首位（LLM01） | 智能体安全评审的对照清单 | [官方页面](https://genai.owasp.org/top-10-for-llm-applications-2026/) |

每接入一个第三方 MCP 服务器，都等于引入一个供应链依赖。2025 年已有安全团队公开演示“工具投毒”攻击（见 [5.6](../05_agent_tech/5.6_security.md)），接入前要审查，接入后要盯更新。

### 评测与运维工具

正文详见[第 6.5 节 评估与运维](../06_ecosystem/6.5_evaluation.md)。智能体的质检贯穿全生命周期（AgentOps）；黄金评测集是企业资产，也是企业在验收谈判中掌握“评估权”的依据。

| 名称 | 类型 | 一句话定位 | 适用场景 | 链接 |
|---|---|---|---|---|
| LangSmith | 评测工具（商业） | LangChain 公司的商业化调试与评估平台，以执行链路追踪为核心能力 | 智能体的调试、评测与追踪 | [官网](https://www.langchain.com/langsmith-platform) |
| Langfuse | 评测工具（开源） | 追踪（tracing）与评测工具，完整记录每一步推理与工具调用链路，可自行部署 | 排障定位与审计留证 | [GitHub](https://github.com/langfuse/langfuse) |

方法论层面，正文引用了两份官方指南可作评测体系建设参考：Anthropic《[Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)》（从 20—50 条源自真实失败的任务起步）与 OpenAI《[评估最佳实践](https://developers.openai.com/api/docs/guides/evaluation-best-practices)》（LLM 评审员先与人工标注对齐）。

### 开放权重模型

正文详见[第 4.4 节 模型选择的商业考量](../04_llm/4.4_model_choice.md)、[第 5.1 节 思维链与推理模型](../05_agent_tech/5.1_cot.md)与[第 6.4 节 部署与数据安全](../06_ecosystem/6.4_deployment.md)。2026 年格局最显著的事实：开放权重的主力供给来自中国厂商；私有化部署已从“能力上的妥协”变为“能力够用”的正常选项。各家基准测试口径不一，以自身任务实测为准。

| 名称 | 类型 | 一句话定位 | 适用场景 | 链接 |
|---|---|---|---|---|
| DeepSeek V3 / R1 / V4 | 开放权重 | R1、V3-0324 及以后的版本以 MIT 许可开放权重，初版 V3 的权重用 DeepSeek 自有许可；R1 公开了训练方法，论文经《自然》同行评审并登上封面，大幅下修行业训练成本预期；V4 于 2026 年 4 月发布预览版，V4-Pro 8 月转为正式版 | 私有化部署、低成本推理 | [V4 公告](https://api-docs.deepseek.com/news/news260424/)｜[更新日志](https://api-docs.deepseek.com/updates/)｜[R1 论文](https://arxiv.org/abs/2501.12948)｜[《自然》论文](https://www.nature.com/articles/s41586-025-09422-z) |
| 通义千问（Qwen） | 开放权重 | 覆盖大小尺寸的完整家族，全球衍生模型最多的开源模型系之一（Hugging Face 统计口径）；多数型号为 Apache 2.0 许可，部分新旗舰（如 Qwen3.8 最大尺寸）改用[自有许可](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B/blob/main/LICENSE)，对大规模商用另设条件 | 私有化部署、按任务混搭不同尺寸 | [GitHub](https://github.com/QwenLM) |
| 智谱 GLM、月之暗面 Kimi | 开放权重 | 持续开放旗舰级权重的国产模型系；GLM-5.3、Kimi K3.1-Pro 等型号用自定义许可，须逐个核对 | 私有化部署备选 | — |
| Meta Llama、Muse Spark Open | 开放权重 | Llama 曾是海外开放权重的代表，2025 年以来迭代放缓；2026 年 10 月 Meta 发布 Muse Spark Open，用自有许可，商用前须核对条款 | 海外生态兼容场景 | [Muse Spark Open 公告](https://research.meta.ai/blog/muse-spark-open) |
| OpenAI gpt-oss | 开放权重 | OpenAI 2025 年 8 月以该系列重返开放权重 | 私有化部署备选 | [GitHub](https://github.com/openai/gpt-oss) |

### 使用本清单的三条提醒

第一，选框架就是绑定人才与生态，招聘与留人成本要一并考虑。第二，低代码与代码框架可以先后使用：先用前者验证场景价值，再用后者重写为生产系统。第三，项目更替很快，AutoGen 2023 年开源、2025 年并入新框架、2026 年仓库归档，选型时请回到 [6.1](../06_ecosystem/6.1_opensource.md) 的方法。
