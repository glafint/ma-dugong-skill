"""Read only the skill's question index. No network access."""
import argparse,csv,datetime,sys
from pathlib import Path
if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
p=argparse.ArgumentParser()
p.add_argument('query',nargs='?',default='')
p.add_argument('--until',type=datetime.date.fromisoformat)
p.add_argument('--id',type=int)
p.add_argument('--limit',type=int,default=5)
args=p.parse_args()
with (Path(__file__).resolve().parents[1]/'references/index.csv').open(encoding='utf-8-sig') as fp:
    data=list(csv.DictReader(fp))
found=[]
words=args.query.lower().split()
for row in data:
    if args.id and int(row['序号'])!=args.id:continue
    if args.until and max(row['首发'],row['更新'])[:10]>str(args.until):continue
    score=sum(4 if w in row['问题'].lower() else 1 if w in row['线索'].lower() else 0 for w in words)
    if words and not score:continue
    found.append((score,row))
for _,row in sorted(found,key=lambda pair:-pair[0])[:max(1,min(args.limit,20))]:
    print('#'+row['序号'],row['首发'],row['问题'],row['链接'])
    print('更新',row['更新'] or '未知','去标记约',row['字数'],'字',row['材料'],row['特征'],row['阅读提示'])
    if not args.until:print(row['时间语境'])
    if not args.until:print('此前同词题，待核对',row['此前30天同词题'] or '无')
if not found:print('没有匹配的索引条目。')
