#!/usr/bin/env python3
import os
import json
import argparse
from datetime import datetime

TODO_FILE = 'todo.json'

def load_todos():
    if not os.path.exists(TODO_FILE):
        return []
    try:
        with open(TODO_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def save_todos(todos):
    with open(TODO_FILE, 'w', encoding='utf-8') as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)

def add_todo(title):
    todos = load_todos()
    new_todo = {
        'id': len(todos) + 1,
        'title': title,
        'completed': False,
        'created_at': datetime.now().isoformat()
    }
    todos.append(new_todo)
    save_todos(todos)
    print(f"添加待办事项: {title}")

def list_todos():
    todos = load_todos()
    if not todos:
        print("暂无待办事项")
        return
    print("\n待办事项列表:")
    print("-" * 80)
    for todo in todos:
        status = "[X]" if todo['completed'] else "[ ]"
        print(f"{status} {todo['id']}. {todo['title']}")
        print(f"   创建时间: {todo['created_at']}")
    print("-" * 80)

def complete_todo(todo_id):
    todos = load_todos()
    for todo in todos:
        if todo['id'] == todo_id:
            todo['completed'] = True
            save_todos(todos)
            print(f"标记待办事项 #{todo_id} 为已完成")
            return
    print(f"未找到 ID 为 {todo_id} 的待办事项")

def delete_todo(todo_id):
    todos = load_todos()
    new_todos = [todo for todo in todos if todo['id'] != todo_id]
    if len(new_todos) == len(todos):
        print(f"未找到 ID 为 {todo_id} 的待办事项")
        return
    # 重新编号
    for i, todo in enumerate(new_todos, 1):
        todo['id'] = i
    save_todos(new_todos)
    print(f"删除待办事项 #{todo_id}")

def main():
    parser = argparse.ArgumentParser(description='命令行待办事项程序')
    subparsers = parser.add_subparsers(dest='command', help='可用命令')
    
    # 添加待办事项
    add_parser = subparsers.add_parser('add', help='添加新的待办事项')
    add_parser.add_argument('title', nargs='+', help='待办事项标题')
    
    # 列出所有待办事项
    subparsers.add_parser('list', help='列出所有待办事项')
    
    # 标记待办事项为已完成
    complete_parser = subparsers.add_parser('complete', help='标记待办事项为已完成')
    complete_parser.add_argument('id', type=int, help='待办事项 ID')
    
    # 删除待办事项
    delete_parser = subparsers.add_parser('delete', help='删除待办事项')
    delete_parser.add_argument('id', type=int, help='待办事项 ID')
    
    args = parser.parse_args()
    
    if args.command == 'add':
        title = ' '.join(args.title)
        add_todo(title)
    elif args.command == 'list':
        list_todos()
    elif args.command == 'complete':
        complete_todo(args.id)
    elif args.command == 'delete':
        delete_todo(args.id)
    else:
        parser.print_help()

if __name__ == '__main__':
    print("欢迎使用待办事项工具")
    main()
