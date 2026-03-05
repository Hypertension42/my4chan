import sqlite3
import json

def check_my_data():
    # 1. 连接数据库
    try:
        con = sqlite3.connect("database.db")
        con.row_factory = sqlite3.Row
        cur = con.cursor()
        print("✅ 数据库连接成功！")
    except Exception as e:
        print(f"❌ 数据库连接失败: {e}")
        return

    # 2. 暴力查全表
    print("\n--- [ 正在扫描全表 ] ---")
    cur.execute("SELECT * FROM post")
    all_rows = [dict(row) for row in cur.fetchall()]
    
    if not all_rows:
        print("⚠️ 警告：数据库表里是空的！请检查你是否执行过 commit()。")
        return

    print(f"统计：表里总共有 {len(all_rows)} 条数据。")

    # 3. 逐条解析，看看字段到底长啥样
    print("\n--- [ 详细数据审计 ] ---")
    for row in all_rows:
        raw_content = row['content'] if row['content'] is not None else "[无内容]"
        # 看看哪些是主帖，哪些是回复
        p_id = row.get('parent_id')
        role = "【主帖 OP】" if not p_id or p_id == 0 else f"【回复 -> 属于主帖 {p_id}】"
        
        print(f"ID: {row['id']} | 内容: {row['content'][:15]}... | 板块: {row['board_id']} | {role}")

    # 4. 尝试进行逻辑组装测试
    print("\n--- [ 模拟 Flask 组装逻辑 ] ---")
    bid_to_test = 1 # 测试 1 号板块
    threads = [p for p in all_rows if p['board_id'] == bid_to_test and (not p['parent_id'])]
    replies = [p for p in all_rows if p['board_id'] == bid_to_test and p['parent_id']]
    
    print(f"板块 {bid_to_test} 的分拣结果：主帖 {len(threads)} 条，回复 {len(replies)} 条。")

    con.close()

if __name__ == "__main__":
    check_my_data()