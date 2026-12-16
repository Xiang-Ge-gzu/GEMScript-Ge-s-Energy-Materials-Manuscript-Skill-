# GEMScript 版本维护

## 版本号

VERSION 中只写数字，Git 标签使用 v 前缀。修正文案、统计或小错误用 1.0.1；新增兼容的章节或功能用 1.1.0；改变默认输出结构、破坏旧用法用 2.0.0。每次发布更新 CHANGELOG.md，已发布的标签保持不变。仅更新内部语料时，独立使用日期和批次号记录。

## 数据版本

v1.1.0 首次公开清洗后的语料。原始资料单独保管。通过 Release 附件分发大型数据。上传新批次前另行核实新增材料的公开授权、第三方许可及个人信息，检查凭据，记录校验值。不要把未经复核的本地工作目录直接推送到 main。

## 日常维护

1. 从更新后的 main 新建分支，例如 git switch -c release/v1.1.1。
2. 在独立的内部项目中校准，人工审阅后只同步 ge-lab-writing 下获准发布的规则。检查 .gitignore 白名单是否需要调整。
3. 运行 python -X utf8 export_guide.py 生成单文件指南。更新 VERSION、CHANGELOG.md 和必要的 README 示例。
4. 用 README 的模拟输入和一段英文测试。复核数字、限定、三版顺序和隐私。
5. 指定文件执行 git add，运行 git diff --cached 和 git diff --cached --check。确认后提交，推送分支，审核合并，按 VERSION 创建同名 v 标签和 Release。
6. 需要查看旧版时运行 git switch --detach v1.0.0，完成后 git switch main。使用 git revert 撤销已共享的变更，并发布修订版。
