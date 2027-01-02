# QA Synth Pro v2.0.1 中文指南

**正式发布于 2027 年 1 月 2 日。** 适用于需要检查英语/中文 → 日语译文的译者、审校人员，以及不能独立判断日语质量的使用者。AI 负责语义审查；最终交付仍需合适的人类审校。可选 Python 工具只检查记录结构、引文与原始输入一致性，不会生成译文或保证语义正确。

[English](README.md) · [日本語](README.ja.md) · [正式发布](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/tag/v2.0.1)

## 四种使用方式

1. **[Quick Start TXT（推荐）](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/QA-Synth-Pro-START.txt)**：下载并打开文本文件，将原文和日语译文填入对应位置，把全文一次发给您已获授权使用的 AI。无需安装、Python 或 JSON。
2. **[下载完整 ZIP](https://github.com/hideyuki001/qa-synth-pro-v2.0/releases/download/v2.0.1/QA-Synth-Pro-v2.0.1.zip)**：解压后阅读 START-HERE.md、使用 TXT，另含指南、示例和可选离线检查器。使用提示词无需安装；只有检查器需要 Python。
3. **[Git Clone](README.md#git-clone-developers-researchers-and-ai-agents)**：适合开发者、研究人员与 AI 智能体。克隆正式标签并执行样例和测试，避免直接把开发分支当作发布版。
4. **[Fork](https://github.com/hideyuki001/qa-synth-pro-v2.0/fork)**：适合自主修改、集成或协作。登录 GitHub，在自己的可用账户或组织中创建 Fork，遵守 MIT 许可证，在独立分支完成验证。[详细步骤](README.md#fork-and-customize)。

## 一次输入，获得可复制的日语改善译文

在 TXT 最后的输入区域替换原文、译文；上下文和术语表可选。将 Explanation language 改为 Simplified Chinese（简体中文）或 Traditional Chinese（繁體中文）。AI 应先显示“改善译文”或“暂定改善译文”，接着提供完整的日语文本块、必需修正、可选建议及复核结果。

示例（虚构）：

~~~text
原文：仅在获得书面批准后，才允许删除记录。
译文：書面による承認を得る前に、記録を削除してもよい。
说明语言：简体中文
~~~

预期：指出“批准前/批准后”条件逆转，并给出可复制的完整日语修正版。若存在未解决的指代或术语问题，HOLD 状态下可提供明确标注的暂定译文，但不得当作正式交付。此示例不是精度保证。

## 繁體中文使用提示

下載正式版 TXT，填入原文及日文譯文，把說明語言改為 Traditional Chinese（繁體中文）。一次送出即可。請先核對「改善譯文」或「暫定改善譯文」及其修正理由，HOLD 代表仍待確認，並非核准交付。

## 验证与限制

[已发布的版本化提示词](https://raw.githubusercontent.com/hideyuki001/qa-synth-pro-v2.0/v2.0.1/quick-review.md) · [智能体使用及验证指南 (English)](AGENT-QUICKSTART.md) · [可选工具安装](INSTALL.md) · [限制](LIMITS.md)

Windows、macOS、Linux 正式整合 CI 各通过 69/69 项测试；这些测试验证软件和格式，不代表全部专业文档的语义正确性。[CI 结果](https://github.com/hideyuki001/qa-synth-pro-v2.0/actions/runs/53251735594)。不要把客户机密资料发送到未经许可的 AI 服务。

正式标签与发布文件保持不变。ZIP 内若仍包含发布前准备状态的表述，以当前在线指南及正式发布页面为准。旧 RC2 作为历史资料保留。
