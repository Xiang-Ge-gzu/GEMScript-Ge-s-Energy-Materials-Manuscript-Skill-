# GEMScript 版本维护

## 版本号

VERSION 中只写数字，Git 标签使用 v 前缀。修正文案、统计或小错误用 1.0.1；新增兼容的章节或功能用 1.1.0；改变默认输出结构、破坏旧用法用 2.0.0。每次发布更新 CHANGELOG.md，已发布的标签保持不变。仅更新内部语料时，独立使用日期和批次号记录。

## 第一次发布

本地 release/v1.0.0 分支已基于远端 main 建立。确认组内已授权公开指南、示例、署名及汇总统计。审阅以下命令的输出。

    git fetch origin
    git diff --stat origin/main...HEAD
    git diff origin/main...HEAD
    git ls-files

确认无误后推送候选分支。

    git push -u origin release/v1.0.0

在 GitHub 创建以 main 为目标的 Pull Request，核对 Files changed 后合并。再从合并后的 main 创建标签。

    git switch main
    git pull --ff-only origin main
    git tag -a v1.0.0 -m "GEMScript 1.0.0"
    git push origin v1.0.0

到 GitHub Releases 选择已推送的标签，复制本版变更记录，按需附上跨平台写作指南.md。不要上传完整项目包。 GitHub Releases 中的源码包会随标签提供。

## 日常维护

1. 从更新后的 main 新建分支，例如 git switch -c release/v1.0.1。
2. 在独立的内部项目中校准，人工审阅后只同步 ge-lab-writing 下获准发布的规则。检查 .gitignore 白名单是否需要调整。
3. 运行 python -X utf8 export_guide.py 生成单文件指南。更新 VERSION、CHANGELOG.md 和必要的 README 示例。
4. 用 README 的模拟输入和一段英文测试。复核数字、限定、三版顺序和隐私。
5. 指定文件执行 git add，运行 git diff --cached 和 git diff --cached --check。确认后提交，按首发流程替换版本号、推送分支、合并、打标签并创建 Release。
6. 需要查看旧版时运行 git switch --detach v1.0.0，完成后 git switch main。使用 git revert 撤销已共享的变更，并发布修订版。
