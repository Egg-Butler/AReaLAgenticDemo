# Terminal Command GRPO Training

用 AReaL 框架训练模型根据自然语言生成终端命令的 demo。支持多轮对话，模型可以多次尝试优化命令。

## 数据集和基座模型

- 数据集: [jiacheng-ye/nl2bash](https://huggingface.co/datasets/jiacheng-ye/nl2bash)
- 基座模型: [Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)

## 文件说明

- `terminal_command_dataset.py` - 数据集处理
- `terminal_command_reward.py` - 奖励函数
- `terminal_command_workflow.py` - 多轮对话 workflow（使用底层 API）
- `terminal_grpo.py` - 训练主程序
- `terminal_grpo.yaml` - 配置文件
- `run_terminal_grpo.sh` - 启动脚本

## 使用

需要先安装 AReaL 框架，然后修改 `terminal_grpo.yaml` 里的配置，最后运行：

```bash
bash run_terminal_grpo.sh
```

注意：这个 repo 不包含 AReaL 框架代码，需要单独安装。

