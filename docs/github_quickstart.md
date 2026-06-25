# GitHub Quickstart

这是你第一次上传项目时要理解的最小知识。

## 1. Git 和 GitHub 的区别

Git 是本地版本管理工具。它记录你每次改了什么。

GitHub 是云端代码托管平台。它让别人能看到你的项目，也让你能展示作品集。

## 2. 最常用的命令

```powershell
git status
git add .
git commit -m "Initial project"
git branch -M main
git remote add origin https://github.com/YOUR_NAME/agent-career-starter.git
git push -u origin main
```

## 3. 一个好项目至少应该有

- `README.md`：说明项目是什么、怎么运行、你学到了什么
- `src/`：主要代码
- `tests/`：测试
- `examples/`：示例输入
- `.gitignore`：不上传缓存、虚拟环境、密钥
- `LICENSE`：开源许可证

## 4. 你的第一个提交怎么写

推荐第一条提交信息：

```text
Initial agent career starter project
```

提交信息要像一句清楚的小标题，说明这次改动做了什么。

## 5. 面试官看什么

面试官通常不会只看代码多不多，而会看：

- 项目能不能运行
- README 是否清楚
- 你是否知道为什么这样设计
- 是否有测试
- 是否有下一步计划
