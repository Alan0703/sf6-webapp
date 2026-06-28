"""共用工具函式。"""


def next_id(existing_ids, prefix, width):
    """依現有 id 產生下一個流水號 id。

    例：next_id(['U001','U002'], 'U', 3) -> 'U003'
        next_id(['C1','C5'], 'C', 1)     -> 'C6'
    """
    nums = []
    for x in existing_ids:
        if x and x.startswith(prefix):
            tail = x[len(prefix):]
            if tail.isdigit():
                nums.append(int(tail))
    n = (max(nums) + 1) if nums else 1
    return f'{prefix}{str(n).zfill(width)}'
