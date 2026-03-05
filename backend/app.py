import os
from flask import Flask , jsonify , request , render_template
import sqlite3


app = Flask(__name__)

@app.route('/api/boards')

def Connect():
    con = sqlite3.connect("database.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    
    a = cur.execute("SELECT * FROM board")
    b = a.fetchall()
    result = []
    for i in b:
        item = {
            "id": i["id"],
            "name": i["name"],
            "slug": i["slug"]
        }
        result.append(item)
    con.close()
    return jsonify(result)


    
@app.route('/api/boards/<int:bid>/posts')
@app.route('/api/boards/<int:bid>/posts')
def get_posts_by_board(bid):
    con = sqlite3.connect("database.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    
    # 1. 别管是不是主帖，把这个板块的所有帖子全拿出来
    cur.execute("SELECT * FROM post WHERE board_id = ?", (bid,))
    all_data = [dict(row) for row in cur.fetchall()]
    
    # 【调试打印】在控制台看看一共抓到了几条
    print(f"--- 调试信息：板块 {bid} 总共有 {len(all_data)} 条记录 ---")

    # 2. 极其宽松的分拣
    threads = []
    replies = []
    
    for p in all_data:
        # 如果 parent_id 为空、是 0、或者根本没有这个字段，就是主帖
        p_id = p.get('parent_id')
        if not p_id or str(p_id) == '0' or str(p_id).strip() == "":
            threads.append(p)
        else:
            replies.append(p)

    # 3. 强力组装
    # 3. 强力组装 (确保类型绝对一致)
    for t in threads:
        t['replies'] = []
        tid = str(t.get('id')).strip()
        for r in replies:
            rid = str(r.get('parent_id')).strip()
            # 这里的打印能让你亲眼看到 '1' == '1'
            print(f"正在比对：主帖ID '{tid}' vs 回复父ID '{rid}'")
            if rid == tid:
                t['replies'].append(r)
        con.close()
    return jsonify(threads)


@app.route('/api/posts',methods=['POST'])
def crate_post():
    con = sqlite3.connect('database.db')
    cur = con.cursor()
    data = request.get_json()
    content = data.get('content')
    title = data.get('title')
    name = "Anonymous"
    cur.execute("INSERT INTO post(content,title,name) VALUES (?,?,?)",(content,title,name))
    con.commit()
    con.close()
    return {"status": "success"},201

@app.route('/api/posts/<int:post_id>/replies',methods=['POST'])
def reply_post(post_id):
    data = request.get_json()
    content = data.get('content')
    name = data.get('name')
    parent_id = post_id
    con = sqlite3.connect('database.db')
    cur = con.cursor()
    cur.execute("INSERT INTO post(content, name, parent_id) VALUES (?,?,?)",(content,name,parent_id))
    con.commit()
    cur.close()
    con.close()
    return {"status": "success"},201

@app.route('/view/board/<int:bid>')
def view_board(bid):
    con = sqlite3.connect("database.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor() 
    
    cur.execute("SELECT * FROM post WHERE board_id = ?",(bid,))
    all_data = [dict(row) for row in cur.fetchall()]
    
    threads = [p for p in all_data if not p.get('parent_id') or str(p.get('parent_id')) == '0']
    replies = [p for p in all_data if p.get('parent_id') and str(p.get('parent_id')) != '0']
    
    for t in threads:
        t['replies'] = [r for r in replies if str(r['parent_id']) == str(t['id'])]
    
    con.close()
    return render_template('board.html', threads=threads)
    
if __name__ == '__main__':
    app.run(debug=True)
