# Terminal Command GRPO Training

这是一个基于 AReaL 框架的强化学习训练 Demo 项目，用于训练模型根据用户输入的自然语言生成并执行终端命令。项目采用多轮对话机制，允许模型在多次尝试中逐步优化生成的命令，以提高命令生成的准确性和成功率。

## 数据集和基座模型

- **数据集**: [jiacheng-ye/nl2bash](https://huggingface.co/datasets/jiacheng-ye/nl2bash) - 自然语言到 Bash 命令的配对数据集
- **基座模型**: [Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) - Qwen2.5 0.5B 指令微调模型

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

