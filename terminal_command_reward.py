import re


def terminal_command_reward_fn(prompt, completions, prompt_ids, completion_ids, command, **kwargs):
    """
    多轮对话的终端命令奖励函数。
    优先检查直接命令，然后从代码块、行内代码等提取。
    """
    generated = completions.strip()
    
    # 先找直接命令
    lines = generated.split('\n')
    direct_command_candidates = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        # 跳过自然语言开头
        if not line.startswith(('I', 'You', 'The', 'This', 'That', 'To', 'Here', 'Please', 'Sorry', 'I\'m')):
            if re.match(r'^[a-zA-Z0-9_/\.\-\s|;&<>`\'":()*?]+$', line) and len(line.split()) <= 30:
                direct_command_candidates.append(line)
    
    # 从代码块提取（优先级更高）
    code_block_pattern = r'```(?:bash|sh|shell)?\s*\n?(.*?)```'
    code_matches = re.findall(code_block_pattern, generated, re.DOTALL | re.IGNORECASE)
    if code_matches:
        generated = code_matches[-1].strip()
    elif direct_command_candidates:
        generated = direct_command_candidates[0]
    else:
        # 从行内代码提取
        inline_code_pattern = r'`([^`]+)`'
        inline_matches = re.findall(inline_code_pattern, generated)
        if inline_matches:
            generated = inline_matches[-1].strip()
        else:
            # 找看起来像命令的行
            command_lines = []
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                if line.startswith(('I', 'You', 'The', 'This', 'That', 'To', 'Here', 'Please', 'Sorry', 'I\'m')):
                    continue
                if re.match(r'^[a-zA-Z0-9_/\.\-\s|;&<>`\'":()*?]+$', line) and len(line.split()) <= 30:
                    command_lines.append(line)
            
            if command_lines:
                generated = command_lines[-1]
            else:
                generated = generated.split('\n')[0].strip()
    
    # 清理
    if generated.startswith('```'):
        generated = generated[3:].strip()
    if generated.endswith('```'):
        generated = generated[:-3].strip()
    generated = re.sub(r'^[$#]\s*', '', generated)
    generated = re.sub(r'<\|im_end\|>.*$', '', generated, flags=re.DOTALL)
    generated = re.sub(r'<\|endoftext\|>.*$', '', generated, flags=re.DOTALL)
    generated = re.sub(r'<\|.*?\|>', '', generated)
    generated = generated.strip()
    
    # 匹配
    generated_base = generated.split()[0].split('/')[-1].lower() if generated.split() else ""
    expected_base = command.strip().split()[0].split('/')[-1].lower() if command.strip().split() else ""
    
    if generated.strip() == command.strip():
        return 1.0
    
    if generated_base == expected_base:
        return 0.5
    
    return 0.0

