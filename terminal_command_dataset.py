import os
from datasets import load_dataset


def get_terminal_command_rl_dataset(path, split, tokenizer, max_length=None):
    local_data_path = "/tmp/nl2bash/nl2bash"
    split_map = {"train": "train", "validation": "dev", "test": "test", "dev": "dev"}
    actual_split = split_map.get(split, split)

    if not path or "nl2bash" in path:
        local_file = f"{local_data_path}/{actual_split}.json"
        if os.path.exists(local_file):
            dataset = load_dataset("json", data_files=local_file, split="train")
        else:
            raise RuntimeError(f"Dataset file not found: {local_file}")
    elif path.endswith(('.json', '.jsonl')):
        dataset = load_dataset("json", data_files=path, split="train")
    else:
        dataset = load_dataset(path=path, split=split)

    def process(sample):
        # 添加系统消息来指导模型生成终端命令
        system_message = {
            "role": "system",
            "content": "You are a helpful assistant that generates terminal commands based on user requests. "
                       "When the user asks for a terminal command, you should directly output the command without explanation. "
                       "The command should be a valid bash/shell command that can be executed in a terminal. "
                       "Do not include any natural language explanation, just output the command itself."
        }
        user_message = {
            "role": "user",
            "content": sample.get("nl", sample.get("instruction", ""))
        }
        return {
            "messages": [system_message, user_message],
            "command": sample.get("bash", sample.get("command", ""))
        }

    dataset = dataset.map(process)
    columns_to_remove = [col for col in dataset.column_names if col not in ["messages", "command"]]
    if columns_to_remove:
        dataset = dataset.remove_columns(columns_to_remove)

    if max_length and tokenizer:
        # 过滤时检查用户消息的长度（不是系统消息）
        def check_length(x):
            # 找到用户消息（通常是最后一个消息）
            user_msg = None
            for msg in x["messages"]:
                if msg["role"] == "user":
                    user_msg = msg
                    break
            if user_msg is None:
                return False
            return len(tokenizer.encode(user_msg["content"])) <= max_length
        dataset = dataset.filter(check_length)

    return dataset

