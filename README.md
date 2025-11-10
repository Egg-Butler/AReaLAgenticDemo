# Terminal Command GRPO Training

基于 AReaL 框架的终端命令生成强化学习训练代码。

## 项目结构

- `terminal_command_dataset.py`: 数据集加载和处理模块
- `terminal_command_reward.py`: 奖励函数实现
- `terminal_grpo.py`: GRPO 训练主程序
- `terminal_grpo.yaml`: 训练配置文件
- `run_terminal_grpo.sh`: 训练启动脚本

## 使用方法

1. 确保已安装 AReaL 框架
2. 配置 `terminal_grpo.yaml` 中的模型路径和训练参数
3. 运行训练脚本：
```bash
bash run_terminal_grpo.sh
```

## 注意事项

本项目不包含 AReaL 框架代码，需要单独安装 AReaL 框架才能运行。

