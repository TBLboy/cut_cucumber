"""兼容保留文件。

原始外部脚本通过该模块把 SDK `Release/` 目录塞进 `sys.path`。
迁移到当前仓库后，统一改为走 `dexbot_bottom_layer` 已验证可用的 SDK 导入逻辑，
因此这里保留为空实现，只用于兼容 `import setup_path` 风格的旧脚本结构。
"""

