import argparse
from pathlib import Path
from datetime import datetime
import shutil
def main():
    parser=argparse.ArgumentParser(description="按修改日期批量整理文件")
    parser.add_argument("--folder",default="测试文件夹",help="要整理的文件夹名")
    args=parser.parse_args()

    folder=Path(args.folder)
    
    for file in sorted(folder.glob("*.*")):
        date=datetime.fromtimestamp(file.stat().st_mtime).strftime("%Y-%m-%d")
        target=folder/date
        target.mkdir(exist_ok=True)
        new_name=f"{date}_{file.name}"
        shutil.move(str(file),str(target/new_name))
        print(f"移动:{file.name}->{date}/{new_name}")

if __name__=="__main__":
    main()

