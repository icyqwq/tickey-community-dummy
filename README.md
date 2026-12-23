# TICKEY Community Dummy

用于检查 TICKEY 社区项目发布、README 展示、版本管理和 CI 的公开测试项目。所有内容都是 dummy，不包含 TICKEY SDK、屏幕驱动、真实波形或密钥。

![Dummy project preview](docs/preview.svg)

[![CI](https://github.com/icyqwq/tickey-community-dummy/actions/workflows/ci.yml/badge.svg)](https://github.com/icyqwq/tickey-community-dummy/actions/workflows/ci.yml)

## 测试范围

- 推送及 Pull Request：生成测试产物，校验版本、源代码提交和 SHA-256，并执行测试。
- `v*` 标签：重新校验后自动创建 GitHub prerelease，附带清单、校验文件及 dummy 文本。
- 社区：测试目标仅为本地 `http://localhost:8766/community/`。
- 分类建议：`education`、`tools`；发布区域由社区账号决定。

## 不可烧录

这不是设备固件。项目不生成 `.bin`、ESP 镜像或 `tickey-release.json`，没有串口访问或烧录操作。
`dummy-release.json` 使用独立测试格式并明确声明 `flashable: false`。
生产固件导入器应该拒绝把这些资产当成可烧录固件。

## 本地运行

需要 Python 3.12 或更新版本，无第三方依赖。

```sh
python -m unittest discover -s tests -v
python tools/build_dummy.py --version 0.1.0 --commit $(git rev-parse HEAD) --output work/release
```

输出包含 `dummy.txt`、`dummy-release.json`、`SHA256SUMS.txt`。同版本和提交生成的内容完全相同。

## 发布新版本

```sh
git tag v0.1.1
git push origin v0.1.1
```

CI 自动运行测试、上传工作流产物并创建对应 prerelease。既有 Release 不会被覆盖。
公开仓库仅使用临时 `GITHUB_TOKEN` 发布自身产物，无私有仓库凭据或 SDK 下载权限。
Pull Request 工作流只有读取权限，发布任务只允许本仓库的 tag push。

## 预期社区检查步骤

1. 未登录浏览，确认名称、简介及预览图布局。
2. 登录本地社区账号，寻找发布入口。
3. 填写本仓库地址、选择版本及分类，检查许可与不可烧录提示。
4. 完成提交后检查详情和版本；每一步保存截图。

若社区没有发布入口或导入 API，应记录为未实现的阻断项；不得写数据库伪造发布成功。

## License

本版本的 `tools/build_dummy.py` 和 `tests/test_dummy.py` 中由 icyqwq 原创的代码适用 [TICKEY Community Dummy License](LICENSE)。这部分代码源码可见，许可保留商用、修改和再分发权，另有限制。不得直接或通过第三方向 Anthropic、代表其行事的主体、其运营或控制的系统或服务、Claude 或其他 Anthropic 模型提供这些代码或允许其访问、使用。使用非 Anthropic 模型且上述对象不会接收、访问或处理这些代码时，可使用 Claude Code 等客户端。

再分发这些代码时须同时保留适用范围、限制条款和原有通知。其他原按 MIT 授权的材料继续适用 MIT。既有授权、第三方许可、独立代码和法律允许的例外不受影响。此仓库未包含或授予 TICKEY SDK、驱动、波形的任何权利。
