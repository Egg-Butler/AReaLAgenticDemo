import re


def terminal_command_reward_fn(prompt, completions, prompt_ids, completion_ids, command, **kwargs):
    """
    多轮对话友好的终端命令奖励函数。
    
    配合系统消息使用，系统消息要求模型直接输出命令。
    奖励函数会优先检查直接命令，然后尝试从代码块、行内代码等提取命令。
    
    在多轮对话中，助手可能会：
    1. 直接输出命令（符合系统消息要求）✅ 优先检查
    2. 在代码块中生成命令
    3. 在行内代码中生成命令
    4. 先回复自然语言，然后才生成命令（不符合系统消息，但需要处理）
    """
    # 尝试从整个回复中提取命令
    generated = completions.strip()
    
    # 0. 优先检查：整个回复是否就是命令（符合系统消息要求）
    # 如果回复看起来像直接命令，优先使用它
    lines = generated.split('\n')
    direct_command_candidates = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        # 检查是否看起来像直接命令（不以自然语言开头，可能是命令）
        # 跳过明显的自然语言开头
        if not line.startswith(('I', 'You', 'The', 'This', 'That', 'To', 'Here', 'Please', 'Sorry', 'I\'m')):
            # 检查是否包含命令特征（字母数字、路径、参数等）
            # 允许更多字符（包括引号、管道符、通配符等）
            if re.match(r'^[a-zA-Z0-9_/\.\-\s|;&<>`\'":()*?]+$', line) and len(line.split()) <= 30:
                direct_command_candidates.append(line)
    
    # 1. 尝试从代码块中提取命令（优先级高于直接命令检查，因为代码块更明确）
    code_block_pattern = r'```(?:bash|sh|shell)?\s*\n?(.*?)```'
    code_matches = re.findall(code_block_pattern, generated, re.DOTALL | re.IGNORECASE)
    if code_matches:
        # 取最后一个代码块（通常是最新的命令）
        generated = code_matches[-1].strip()
    elif direct_command_candidates:
        # 2. 如果找到直接命令候选，使用第一个（符合系统消息要求）
        generated = direct_command_candidates[0]
    else:
        # 3. 尝试从行内代码中提取
        inline_code_pattern = r'`([^`]+)`'
        inline_matches = re.findall(inline_code_pattern, generated)
        if inline_matches:
            # 取最后一个行内代码
            generated = inline_matches[-1].strip()
        else:
            # 4. 尝试从回复中提取看起来像命令的行（包括自然语言后的命令）
            command_lines = []
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                # 跳过明显的自然语言开头
                if line.startswith(('I', 'You', 'The', 'This', 'That', 'To', 'Here', 'Please', 'Sorry', 'I\'m')):
                    continue
                # 检查是否看起来像命令
                if re.match(r'^[a-zA-Z0-9_/\.\-\s|;&<>`\'":()*?]+$', line) and len(line.split()) <= 30:
                    command_lines.append(line)
            
            if command_lines:
                # 取最后一个看起来像命令的行
                generated = command_lines[-1]
            else:
                # 5. 回退到原始逻辑：取第一行
                generated = generated.split('\n')[0].strip()
    
    # 清理命令
    if generated.startswith('```'):
        generated = generated[3:].strip()
    if generated.endswith('```'):
        generated = generated[:-3].strip()
    # 移除可能的 $ 或 # 提示符
    generated = re.sub(r'^[$#]\s*', '', generated)
    # 移除模型生成的结束标记（如 <|im_end|>, <|endoftext|> 等）
    generated = re.sub(r'<\|im_end\|>.*$', '', generated, flags=re.DOTALL)
    generated = re.sub(r'<\|endoftext\|>.*$', '', generated, flags=re.DOTALL)
    generated = re.sub(r'<\|.*?\|>', '', generated)  # 移除其他可能的标记
    generated = generated.strip()
    
    # 提取命令基础（第一个词）
    generated_base = generated.split()[0].split('/')[-1].lower() if generated.split() else ""
    expected_base = command.strip().split()[0].split('/')[-1].lower() if command.strip().split() else ""
    
    # 完全匹配
    if generated.strip() == command.strip():
        return 1.0
    
    # 命令基础匹配（命令名相同）
    if generated_base == expected_base:
        return 0.5
    
    return 0.0

