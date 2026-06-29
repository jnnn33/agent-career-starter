# Agent Career Starter

一个面向 AI Agent 岗位新人的第一个 GitHub 项目。

它不是调用大模型的聊天玩具，而是一个小型的 agent 求职学习雷达：输入目标岗位描述，程序会分析岗位需要的能力，推荐值得学习的热门开源项目，并生成一个可以继续迭代的作品路线图。

## 这个项目适合谁

- 刚开始使用 GitHub 的毕业生
- 想找 AI Agent / LLM 应用开发 / Agentic AI 工程岗位的人
- 想做一个能被面试官快速看懂的第一个作品集项目的人

## 你会学到什么

- GitHub 项目应该有哪些基本文件
- 如何把一个想法拆成可以运行、可以测试、可以展示的代码
- AI Agent 岗位常见能力：工具调用、RAG、多 agent 协作、评估、部署、可观测性
- 如何从热门开源项目中提炼自己的求职作品

## 推荐学习的热门 Agent 项目

这些仓库适合用来观察行业方向，但你的第一个项目不应该直接复制它们，而应该做一个小而完整、能解释清楚的作品。

| 仓库 | 适合学习什么 |
| --- | --- |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 状态机、图结构工作流、可控 agent 编排 |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 角色分工、多 agent 协作、任务流 |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 多 agent 对话、协作式解决问题 |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 软件工程 agent、代码修改、开发工作流 |
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | 浏览器自动化、工具使用、网页任务 agent |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | Agent SDK、工具、handoff、trace 思维 |
| [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | 结构化输出、类型校验、可靠 agent |
| [continuedev/continue](https://github.com/continuedev/continue) | 编程助手、IDE 工作流、开发者工具 |

## 快速开始

需要 Python 3.10 或更高版本。

```powershell
cd D:\codex\github\agent-career-starter
$env:PYTHONPATH='src'
python -m unittest
python -m agent_career_starter --job-file examples\agent_job_description.txt
```

也可以直接输入你的目标岗位：

```powershell
$env:PYTHONPATH='src'
python -m agent_career_starter "AI Agent engineer with RAG, tool calling, browser automation and evaluation"
```

如果你想把报告交给其他程序处理，可以输出 JSON：

```powershell
$env:PYTHONPATH='src'
python -m agent_career_starter --job-file examples\agent_job_description.txt --json
```

也可以对比多个岗位描述：

```powershell
$env:PYTHONPATH='src'
python -m agent_career_starter --jobs-dir examples\job_descriptions
```

对比报告同样支持 JSON：

```powershell
$env:PYTHONPATH='src'
python -m agent_career_starter --jobs-dir examples\job_descriptions --json
```

## 项目结构

```text
agent-career-starter/
  README.md
  pyproject.toml
  src/agent_career_starter/
    cli.py
    planner.py
    radar.py
    models.py
  tests/
    test_planner.py
  examples/
    agent_job_description.txt
  docs/
    github_quickstart.md
    learning_path.md
```

## 你可以怎么改造它

第一版已经完成了“能运行、能测试、能讲清楚”。后续你可以按下面顺序继续升级：

1. 增加真实岗位数据：保存 10 个你感兴趣的 JD，并生成对比报告。
2. 增加 LLM 版本：接入 OpenAI 或其他模型，让分析更自然。
3. 增加 RAG：把热门仓库 README 保存到本地，再检索推荐。
4. 增加 Web 页面：用一个简单前端展示技能雷达和学习路径。
5. 增加 GitHub Actions：每次提交自动运行测试。（本项目已经放入 `.github/workflows/tests.yml` 作为第一版。）

## 面试时怎么介绍

可以这样说：

> 我做了一个面向 AI Agent 岗位的求职学习雷达。它会从岗位描述中抽取技能信号，把这些信号映射到 agent 工程能力，并推荐对应的开源项目和作品迭代路线。我用这个项目练习了 GitHub 项目结构、测试、命令行工具、需求拆解，也为后续接入真实 LLM、RAG 和 GitHub Actions 留好了扩展点。
