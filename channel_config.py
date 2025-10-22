# -*- coding: utf-8 -*-
"""
渠道配置文件 - 通用配置
用于 fill_template_daily-MXVIP.py 和 generate_simple_reports-MXVIP.py

配置说明：
1. 渠道命名格式：部门简称_推广类型_推广媒体_推广方式_总代名称
   例如：A8_111_KKK_BBB_YT
   
2. 自动识别规则：根据第二段代码（推广类型）自动判断分类
   - 111 -> 投放
   - 222 -> 网红
   - 333 -> 短信（群发/短信群发类）
   - 444 -> 外部合作
   - 555 -> 任务岛
   - 666 -> 私域
   - OP  -> 运营
"""

# ==================== 推广类型映射规则（写死在代码中）====================
# 根据命名格式的第二段自动识别推广类型
PROMOTION_TYPE_MAPPING = {
    '111': '投放',
    '222': '网红',
    '333': '短信',    # 群发/短信群发类
    '444': '外部合作',
    '555': '任务岛',
    '666': '私域',
    'OP': '运营',     # 召回、分发
}

# 推广媒体映射
MEDIA_MAPPING = {
    'KKK': 'KKK',
    'SSS': '快手',
    'YYY': 'TK',
    'TTT': 'Twitter',
    'GGG': '会盟',
    'III': 'INS',
    'QQQ': '其他',
    'WWW': 'WS',
    'ZZZ': '群控',
    'RRR': 'bigo',
}

# 推广方式映射
METHOD_MAPPING = {
    'AAA': 'H5',
    'BBB': 'PWA',
    'CCC': '乌甲包',
    'DDD': '谷歌包',
    'EEE': 'APK',
    'PPP': 'ios苹果包',
    'FFF': '小米包',
}

# ==================== 渠道规则配置 ====================
# 所有渠道的代码、名称和分类定义
# 分类会根据名称自动识别，也可以手动覆盖
CHANNEL_RULES = [
    # 短信渠道 (333开头)
    {'代码': '1102', '名称': 'TL_333_XXX_AAA_DP', '分类': None},  # 自动识别为'短信'
    {'代码': '1103', '名称': 'TL_333_XXX_AAA_JG', '分类': None},
    {'代码': '1107', '名称': 'TL_333_XXX_AAA_A81', '分类': None},
    {'代码': '1113', '名称': 'TL_333_XXX_AAA_DX2', '分类': None},
    
    # 网红渠道 (222开头)
    {'代码': '1109', '名称': 'TL_222_III_AAA_HZ', '分类': None},  # 自动识别为'网红'
    
    # 投放渠道 (111开头)
    {'代码': '1104', '名称': 'TL_111_KKK_BBB_A8', '分类': None},  # 自动识别为'投放'
    {'代码': '1105', '名称': 'TL_111_KKK_BBB_TF', '分类': None},
    {'代码': '1106', '名称': 'TL_111_KKK_BBB_XN', '分类': None},
    {'代码': '1108', '名称': 'TL_111_KKK_BBB_A82', '分类': None},
    {'代码': '1110', '名称': 'TL_111_GGG_AAA_A8', '分类': None},
    {'代码': '1111', '名称': 'TL_111_KKK_BBB_OK', '分类': None},
    {'代码': '1112', '名称': 'TL_111_QQQ_AAA_A8SEO', '分类': None},
    {'代码': '1145', '名称': 'A8_111_KKK_BBB_YT', '分类': None},
    {'代码': '1146', '名称': 'A8_111_KKK_BBB_DUDU', '分类': None},
    {'代码': '1147', '名称': 'A8_111_KKK_BBB_R1', '分类': None},
    {'代码': '1148', '名称': 'A8_111_KKK_BBB_GZ', '分类': None},
    {'代码': '1149', '名称': 'A8_111_KKK_BBB_CHOW', '分类': None},
    {'代码': '1150', '名称': 'A8_111_GGG_DDD_LS', '分类': None},
]

# 自动识别分类并填充
def _auto_detect_category(name):
    """
    根据命名规则自动识别分类
    命名格式：部门简称_推广类型_推广媒体_推广方式_总代名称
    例如：A8_111_KKK_BBB_YT
    """
    try:
        parts = name.split('_')
        if len(parts) >= 2:
            promotion_type_code = parts[1]  # 第二段是推广类型代码
            return PROMOTION_TYPE_MAPPING.get(promotion_type_code, '其他')
    except:
        pass
    return '其他'

# 自动填充分类
for rule in CHANNEL_RULES:
    if rule['分类'] is None:
        rule['分类'] = _auto_detect_category(rule['名称'])

# ==================== 辅助函数 ====================

def parse_channel_name(name):
    """
    解析渠道名称，提取各部分信息
    命名格式：部门简称_推广类型_推广媒体_推广方式_总代名称
    
    Args:
        name: 渠道名称
    
    Returns:
        dict: 包含各部分信息的字典
    """
    result = {
        '部门': '',
        '推广类型': '',
        '推广媒体': '',
        '推广方式': '',
        '总代名称': '',
        '分类': '其他'
    }
    
    try:
        parts = name.split('_')
        if len(parts) >= 5:
            result['部门'] = parts[0]
            result['推广类型'] = PROMOTION_TYPE_MAPPING.get(parts[1], parts[1])
            result['推广媒体'] = MEDIA_MAPPING.get(parts[2], parts[2])
            result['推广方式'] = METHOD_MAPPING.get(parts[3], parts[3])
            result['总代名称'] = parts[4]
            result['分类'] = PROMOTION_TYPE_MAPPING.get(parts[1], '其他')
        elif len(parts) >= 2:
            result['部门'] = parts[0]
            result['分类'] = PROMOTION_TYPE_MAPPING.get(parts[1], '其他')
    except:
        pass
    
    return result


def get_channel_by_code(code):
    """
    根据代码获取渠道信息
    
    Args:
        code: 渠道代码（字符串）
    
    Returns:
        dict: 渠道信息字典，如果未找到则返回None
    """
    for rule in CHANNEL_RULES:
        if rule['代码'] == str(code):
            return rule
    return None


def get_or_create_channel(code, name):
    """
    获取或创建渠道信息（自动识别分类）
    
    Args:
        code: 渠道代码
        name: 渠道名称
    
    Returns:
        dict: 渠道信息字典
    """
    # 先尝试从已有规则中查找
    channel = get_channel_by_code(code)
    if channel:
        return channel
    
    # 如果没有找到，根据命名规则自动创建
    category = _auto_detect_category(name)
    new_channel = {
        '代码': str(code),
        '名称': name,
        '分类': category
    }
    
    # 添加到规则列表中（运行时动态添加）
    CHANNEL_RULES.append(new_channel)
    
    return new_channel


def get_channels_by_category(category):
    """
    根据分类获取所有渠道
    
    Args:
        category: 分类名称（'短信'、'网红'、'投放'等）
    
    Returns:
        list: 该分类下的所有渠道列表
    """
    return [rule for rule in CHANNEL_RULES if rule['分类'] == category]


def get_code_to_category_map():
    """
    获取代码到分类的映射字典
    
    Returns:
        dict: {代码: 分类} 的映射
    """
    return {rule['代码']: rule['分类'] for rule in CHANNEL_RULES}


def get_code_to_name_map():
    """
    获取代码到名称的映射字典
    
    Returns:
        dict: {代码: 名称} 的映射
    """
    return {rule['代码']: rule['名称'] for rule in CHANNEL_RULES}


def validate_channel_rules():
    """
    验证渠道规则配置的有效性
    
    Returns:
        tuple: (是否有效, 错误信息列表)
    """
    errors = []
    codes = set()
    
    valid_categories = ['短信', '网红', '投放', '外部合作', '任务岛', '私域', '运营', '其他']
    
    for idx, rule in enumerate(CHANNEL_RULES):
        # 检查必需字段
        if '代码' not in rule:
            errors.append(f"第 {idx+1} 条规则缺少'代码'字段")
        elif rule['代码'] in codes:
            errors.append(f"代码 '{rule['代码']}' 重复")
        else:
            codes.add(rule['代码'])
        
        if '名称' not in rule:
            errors.append(f"第 {idx+1} 条规则缺少'名称'字段")
        
        if '分类' not in rule:
            errors.append(f"第 {idx+1} 条规则缺少'分类'字段")
        elif rule['分类'] not in valid_categories:
            errors.append(f"第 {idx+1} 条规则的分类 '{rule['分类']}' 不在支持的分类中")
    
    return len(errors) == 0, errors


# ==================== 配置验证 ====================
if __name__ == "__main__":
    # 当直接运行此文件时，验证配置
    is_valid, errors = validate_channel_rules()
    
    if is_valid:
        print("[OK] Channel configuration validated successfully!")
        print(f"\nTotal channels configured: {len(CHANNEL_RULES)}")
        
        # 按分类统计
        categories = {}
        for rule in CHANNEL_RULES:
            cat = rule['分类']
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(rule)
        
        for cat, rules in sorted(categories.items()):
            print(f"\n[{cat}] - {len(rules)} channels:")
            for rule in rules:
                print(f"  - {rule['代码']}: {rule['名称']}")
        
        # 测试自动识别
        print("\n\nTesting auto-detection:")
        test_names = [
            'A8_111_KKK_BBB_TEST1',  # Should be: 投放
            'A8_222_SSS_BBB_TEST2',  # Should be: 网红
            'TL_333_YYY_CCC_TEST3',  # Should be: 短信
        ]
        for test_name in test_names:
            parsed = parse_channel_name(test_name)
            print(f"  {test_name}")
            print(f"    -> Category: {parsed['分类']}, Type: {parsed['推广类型']}, Media: {parsed['推广媒体']}, Method: {parsed['推广方式']}")
    else:
        print("[ERROR] Channel configuration validation failed!")
        print("\nErrors:")
        for error in errors:
            print(f"  - {error}")

