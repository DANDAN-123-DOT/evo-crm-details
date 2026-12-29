#!/usr/bin/env python3
"""离线查阅 EVO CRM 详情页 62 张业务组件卡片、图层、变量、状态与栅格。仅使用 Python 3 标准库，无网络访问。"""
import argparse
import json
import math
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HOME = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((HOME / name).read_text(encoding='utf-8'))


CATALOG = read('references/catalog.json')
CARDS = CATALOG['cards']
SECTIONS = CATALOG['sections']
SOURCE = CATALOG['source']
BY_SLUG = {x['slug']: x for x in CARDS}
BY_SECTION = {s['section']: s for s in SECTIONS}


def normalize(s):
    return re.sub(r'[\W_]+', '', unicodedata.normalize('NFKC', s).casefold())


def key_for(s):
    s = s.strip()
    if '://' in s:
        u = urlsplit(s)
        if SOURCE['fileKey'] not in u.path.split('/'):
            raise ValueError('此链接不属于 EVO Crm 原文件。请按卡片名称或短名检索。')
        s = parse_qs(u.query).get('node-id', [''])[0]
        if not s:
            raise ValueError('链接中缺少具体节点 ID。')
    return s.replace('-', ':') if re.fullmatch(r'\d+-\d+', s) else s


def exact(s):
    key = key_for(s)
    if not normalize(key):
        raise ValueError('请给出卡片名、短名或原节点 ID。')
    if key.lower() in BY_SLUG:
        return BY_SLUG[key.lower()]
    if key.isdigit():
        cands = [x for x in CARDS if x['id'].endswith(':' + key)]
        if len(cands) == 1:
            return cands[0]
        if cands:
            raise ValueError('匹配多张卡，请给完整节点 ID（如 3330:43931）或短名：' + '、'.join(c['slug'] for c in cands))
    matches = [x for x in CARDS if x['id'] == key or any(
        normalize(t) == normalize(key) for t in [x['label'], x['figmaName'], *x['aliases']])]
    if len(matches) == 1:
        return matches[0]
    if matches:
        raise ValueError('匹配多张卡，请指定短名：' + '、'.join(c['slug'] for c in matches))
    raise ValueError('没有完全匹配的卡片。可运行 find 搜索候选项。')


def search(query):
    if not query.strip():
        return CARDS
    raw = key_for(query)
    q = normalize(raw)
    if not q:
        return []
    if re.fullmatch(r'(?:\d+:)?\d+', raw):
        if raw == SOURCE['id']:
            return CARDS
        for sec in SECTIONS:
            if raw == sec['id'] or (':' not in raw and sec['id'].endswith(':' + raw)):
                return [BY_SLUG[k] for k in sec['cards']]
        return [c for c in CARDS if c['id'] == raw or (':' not in raw and c['id'].endswith(':' + raw))
                or any(part['id'] == raw for part in c['parts'])]

    def has(*terms):
        return any(term in q for term in terms)

    cues = {
        'state-no-permission': has('无权限', '没有权限', '权限不足', '无查看权限', '申请权限'),
        'state-no-match': has('筛选无结果', '筛选为空', '搜索无结果', '清除筛选'),
        'state-empty': has('暂无数据', '空数据', '空态') and not has('筛选'),
        'state-loading': has('加载中', '骨架屏', 'loading', 'skeleton'),
        'state-error': has('加载失败', '网络错误', '重新加载'),
        'state-ai-unavailable': has('ai暂不可用', 'ai降级', 'ai失败', '重新生成'),
        'state-editing': has('编辑中', '行内编辑'),
        'state-submitting': has('提交中', '防重复'),
        'state-success': has('操作成功', '提交成功', '已提交'),
        'state-anomaly': has('数据异常', '逾期提醒'),
        'state-first-use': has('首次使用', '新手引导', '沟通模板'),
        'profile-archive': has('基础档案', '完整档案', '24项', '三列字段'),
        'graph-flat': has('知识图谱', '极简扁平', '方案02'),
        'graph-hex-iso': has('等轴测', '六边形', '方案03'),
        'graph-porcelain': has('白瓷', '蓝釉', '方案04'),
        'graph-radial': has('半圆', '径向', '穹顶', '方案05'),
        'graph-liquid-3d': has('液态', '光学沙盘', '毛玻璃', '方案06'),
        'biz-diff': has('版本对比', '字段变更', '变更对比', 'diff'),
        'biz-sandbox': has('交付沙盘', '3d交付'),
        'biz-station': has('工段详情', '智能装配', '工序'),
        'biz-map': has('客户地图', '客户位置', '地理位置'),
        'biz-preview': has('附件预览', 'pdf预览', '文档预览'),
        'biz-docs': has('关联单据'),
        'table-detail': has('明细表', '报价明细'),
        'table-grouped': has('分组表', '分期回款表'),
        'table-tree': has('树形表', '物料清单', 'bom'),
        'task-approval': has('审批决策', '待我审批', '批准'),
        'task-risk': has('风险处理', '交付风险', '高危卡点'),
        'task-todo': has('待办清单', '新建待办', 'checklist'),
    }

    grams = set(re.findall(r'(?=([\u3400-\u9fff]{2}))', q))

    def score(c):
        names = [normalize(p) for p in [c['slug'], c['label'], c['figmaName'], *c['aliases']]]
        if q in names:
            return 500
        if q == normalize(c['category']):
            return 450
        bonus = 150 if cues.get(c['slug']) else 0
        phrases = [p for p in names if len(p) >= 2 and p in q
                   and (not p.isascii() or len(p) >= 3)]
        if phrases:
            return 160 + max(map(len, phrases)) * 3 + len(set(phrases)) + bonus
        if bonus:
            return 200
        if any(q in p for p in names):
            return 130
        if len(q) >= 2 and q in normalize(c['intent'] + ' ' + c['fields'] + ' ' + c['category']):
            return 70
        if len(q) < 2:
            return 0
        labels = ' '.join(names)
        body = normalize(c['intent'] + ' ' + c['fields'])
        a = sum(g in labels for g in grams)
        b = sum(g in body for g in grams)
        return (3 * a + b) if a >= 2 or (a and b) or b >= 3 else 0

    ranked = sorted(((score(c), c) for c in CARDS), key=lambda pair: (-pair[0], pair[1]['section']))
    if not ranked or ranked[0][0] == 0:
        return []
    minimum = 120 if ranked[0][0] >= 160 else 0
    return [c for s, c in ranked if s > minimum]


def grid(width, cols, gutter):
    if not math.isfinite(width) or width <= 0:
        raise ValueError('请提供有效的正数净宽。')
    if not 1 <= cols <= 4:
        raise ValueError('--cols 仅支持 1 至 4 列。')
    if width <= (cols - 1) * gutter:
        raise ValueError('净宽不足以容纳列间距。')
    card_w = (width - (cols - 1) * gutter) / cols
    boxes = [{'col': i + 1, 'x': round(i * (card_w + gutter), 2), 'width': round(card_w, 2)}
             for i in range(cols)]
    return {
        'contentWidth': width,
        'cols': cols,
        'gutter': gutter,
        'cardWidth': round(card_w, 2),
        'defaultSpecWidth': SOURCE['defaultCardWidth'],
        'minHeight': SOURCE['minCardHeight'],
        'cards': boxes,
    }


def summary(c):
    return {k: c[k] for k in ('slug', 'label', 'id', 'type', 'size', 'intent')}


def walk(node):
    yield node
    for child in node.get('children', []):
        yield from walk(child)


def inspect_layer(c, node, depth, texts):
    root = read(c['layers'])
    if node:
        nid = key_for(node)
        root = next((n for n in walk(root) if n['id'] == nid or (':' not in nid and n['id'].endswith(':' + nid))), None)
        if root is None:
            raise ValueError('该图层不属于选定的原卡。')
    if texts:
        return [{k: n[k] for k in ('id', 'characters', 'fontName', 'fontSize', 'width', 'height') if k in n}
                for n in walk(root) if n['type'] == 'TEXT']

    def trim(n, remaining):
        out = {k: v for k, v in n.items() if k != 'children'}
        children = n.get('children', [])
        if children:
            if remaining > 0:
                out['children'] = [trim(ch, remaining - 1) for ch in children]
            else:
                out['childCount'] = len(children)
        return out

    return trim(root, depth)


def section_info(num):
    if num not in BY_SECTION:
        raise ValueError(f'分组号需为 1 至 {len(SECTIONS)}。')
    sec = dict(BY_SECTION[num])
    sec['cards'] = [summary(BY_SLUG[k]) for k in sec['cards']]
    return sec


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='cmd', required=True)

    p = sub.add_parser('find', help='按业务词、组件名或 Figma ID 检索卡片，缺省列出全部 62 张')
    p.add_argument('query', nargs='*')
    p.add_argument('--limit', type=int, default=62, metavar='N')

    p = sub.add_parser('show', help='查原节点、类型、所需数据、复刻要点与预览路径')
    p.add_argument('card')

    p = sub.add_parser('layers', help='查原卡图层树或文字清单')
    p.add_argument('card')
    p.add_argument('--node', help='指定原卡内子图层 ID')
    p.add_argument('--depth', type=int, default=1, choices=range(0, 13), metavar='0-12')
    p.add_argument('--texts', action='store_true', help='仅列出文字图层')

    p = sub.add_parser('section', help='按分组号（1-15）查看整组组件')
    p.add_argument('index', type=int, choices=range(1, len(SECTIONS) + 1))

    sub.add_parser('states', help='快速列出 12 种标准组件状态卡')

    p = sub.add_parser('grid', help='按详情页净宽计算等宽列布局（默认 3 列、槽宽 8px）')
    p.add_argument('width', type=float)
    p.add_argument('--cols', type=int, default=3)
    p.add_argument('--gutter', type=float, default=8)

    p = sub.add_parser('tokens', help='按变量名、ID、色值、Web/iOS 名称或用途查询')
    p.add_argument('keyword', nargs='?', default='')

    args = parser.parse_args()
    try:
        if args.cmd == 'find':
            results = search(' '.join(args.query))[:args.limit]
            if not results:
                print('没有匹配项。运行 find 列出全部，或查看 references/index.md。', file=sys.stderr)
                return 1
            for c in results:
                print(c['slug'], f"{c['section']:02d}-{c['category']}", c['label'], c['id'],
                      '×'.join(map(str, c['size'])), c['intent'], sep='  ')
            return 0
        if args.cmd == 'show':
            result = dict(exact(args.card))
            result['previewPath'] = str(HOME / result['preview'])
            result['layersPath'] = str(HOME / result['layers'])
        elif args.cmd == 'layers':
            result = inspect_layer(exact(args.card), args.node, args.depth, args.texts)
        elif args.cmd == 'section':
            result = section_info(args.index)
        elif args.cmd == 'states':
            result = section_info(13)
        elif args.cmd == 'grid':
            result = grid(args.width, args.cols, args.gutter)
        elif args.cmd == 'tokens':
            result = read('references/tokens.json')
            kw = args.keyword.casefold()
            result['tokens'] = [t for t in result['tokens'] if any(
                kw in str(v).casefold() for v in t.values())]
            if not result['tokens']:
                raise ValueError('未找到匹配的变量。可不带参数运行 tokens 查看全部 34 项。')
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
        return 0
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    sys.exit(main())
