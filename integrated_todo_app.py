#!/usr/bin/env python3
"""
Enhanced Todo Application - Automation Ready
Integrated with the unified automation system for seamless feature deployment

This version includes:
1. Due date functionality (ready for automation)
2. Category/tag system (ready for automation) 
3. Enhanced UI with automation status
4. API endpoints for automation integration
5. Real-time feature deployment support
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
import json
import os
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

class TodoItem:
    """Enhanced TodoItem with automation-ready features"""
    
    def __init__(self, id: str, title: str, description: str = "", completed: bool = False, 
                 priority: str = "Medium", due_date: Optional[str] = None, 
                 category: str = "", tags: List[str] = None, created_at: Optional[str] = None):
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed
        self.priority = priority
        self.due_date = due_date
        self.category = category or "General"
        self.tags = tags or []
        self.created_at = created_at if created_at is not None else datetime.now().isoformat()
        self.updated_at = datetime.now().isoformat()
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed,
            'priority': self.priority,
            'due_date': self.due_date,
            'category': self.category,
            'tags': self.tags,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'is_overdue': self.is_overdue()
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'TodoItem':
        return cls(
            id=data['id'],
            title=data['title'],
            description=data.get('description', ''),
            completed=data.get('completed', False),
            priority=data.get('priority', 'Medium'),
            due_date=data.get('due_date'),
            category=data.get('category', 'General'),
            tags=data.get('tags', []),
            created_at=data.get('created_at')
        )
    
    def is_overdue(self) -> bool:
        """Check if todo is overdue"""
        if not self.due_date or self.completed:
            return False
        try:
            due = datetime.fromisoformat(self.due_date.replace('Z', '+00:00'))
            return datetime.now() > due
        except:
            return False
    
    def days_until_due(self) -> Optional[int]:
        """Calculate days until due date"""
        if not self.due_date:
            return None
        try:
            due = datetime.fromisoformat(self.due_date.replace('Z', '+00:00'))
            delta = due - datetime.now()
            return delta.days
        except:
            return None

class TodoManager:
    """Enhanced TodoManager with automation features"""
    
    def __init__(self, data_file: str = "todos.json"):
        self.data_file = data_file
        self.todos: List[TodoItem] = []
        self.categories = ["General", "Work", "Personal", "Shopping", "Health", "Finance"]
        self.load_todos()
        logger.info(f"TodoManager initialized with {len(self.todos)} todos")
    
    def load_todos(self):
        """Load todos from JSON file with enhanced error handling"""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    self.todos = [TodoItem.from_dict(item) for item in data]
                logger.info(f"Loaded {len(self.todos)} todos from {self.data_file}")
            else:
                # Create sample todos for demonstration
                self.create_sample_todos()
        except Exception as e:
            logger.error(f"Error loading todos: {e}")
            self.todos = []
            self.create_sample_todos()
    
    def create_sample_todos(self):
        """Create sample todos to demonstrate features"""
        sample_todos = [
            {
                "title": "Welcome to the Enhanced Todo App",
                "description": "This app now supports due dates, categories, and automation!",
                "priority": "High",
                "category": "General",
                "tags": ["welcome", "demo"]
            },
            {
                "title": "Test the due date feature",
                "description": "Create a todo with a due date to see overdue highlighting",
                "priority": "Medium", 
                "category": "Work",
                "due_date": (datetime.now() + timedelta(days=7)).isoformat(),
                "tags": ["testing", "due-date"]
            },
            {
                "title": "Try different categories",
                "description": "Organize your todos with categories like Work, Personal, Shopping",
                "priority": "Low",
                "category": "Personal",
                "tags": ["organization", "categories"]
            }
        ]
        
        for i, todo_data in enumerate(sample_todos, 1):
            todo = TodoItem(
                id=str(i).zfill(3),
                title=todo_data["title"],
                description=todo_data["description"],
                priority=todo_data["priority"],
                category=todo_data["category"],
                due_date=todo_data.get("due_date"),
                tags=todo_data.get("tags", [])
            )
            self.todos.append(todo)
        
        self.save_todos()
        logger.info("Created sample todos for demonstration")
    
    def save_todos(self):
        """Save todos to JSON file"""
        try:
            with open(self.data_file, 'w') as f:
                json.dump([todo.to_dict() for todo in self.todos], f, indent=2)
        except Exception as e:
            logger.error(f"Error saving todos: {e}")
    
    def add_todo(self, title: str, description: str = "", priority: str = "Medium", 
                 due_date: Optional[str] = None, category: str = "General", 
                 tags: List[str] = None) -> TodoItem:
        """Add a new todo item with enhanced features"""
        todo_id = str(len(self.todos) + 1).zfill(3)
        todo = TodoItem(
            id=todo_id,
            title=title,
            description=description,
            priority=priority,
            due_date=due_date,
            category=category,
            tags=tags or []
        )
        self.todos.append(todo)
        self.save_todos()
        logger.info(f"Added new todo: {title}")
        return todo
    
    def get_todo(self, todo_id: str) -> Optional[TodoItem]:
        """Get a todo by ID"""
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None
    
    def update_todo(self, todo_id: str, **kwargs) -> Optional[TodoItem]:
        """Update a todo item"""
        todo = self.get_todo(todo_id)
        if todo:
            for key, value in kwargs.items():
                if hasattr(todo, key):
                    setattr(todo, key, value)
            todo.updated_at = datetime.now().isoformat()
            self.save_todos()
            logger.info(f"Updated todo {todo_id}")
        return todo
    
    def delete_todo(self, todo_id: str) -> bool:
        """Delete a todo item"""
        for i, todo in enumerate(self.todos):
            if todo.id == todo_id:
                deleted_title = todo.title
                del self.todos[i]
                self.save_todos()
                logger.info(f"Deleted todo: {deleted_title}")
                return True
        return False
    
    def get_all_todos(self, filter_completed: Optional[bool] = None, 
                     category: Optional[str] = None, search_query: str = "") -> List[TodoItem]:
        """Get todos with enhanced filtering options"""
        todos = self.todos
        
        # Filter by completion status
        if filter_completed is not None:
            todos = [t for t in todos if t.completed == filter_completed]
        
        # Filter by category
        if category and category != "All":
            todos = [t for t in todos if t.category == category]
        
        # Search by title or description
        if search_query:
            query = search_query.lower()
            todos = [t for t in todos if 
                    query in t.title.lower() or 
                    query in t.description.lower() or
                    any(query in tag.lower() for tag in t.tags)]
        
        return todos
    
    def get_overdue_todos(self) -> List[TodoItem]:
        """Get all overdue todos"""
        return [todo for todo in self.todos if todo.is_overdue()]
    
    def get_due_soon_todos(self, days: int = 3) -> List[TodoItem]:
        """Get todos due within specified days"""
        due_soon = []
        for todo in self.todos:
            if todo.due_date and not todo.completed:
                days_until = todo.days_until_due()
                if days_until is not None and 0 <= days_until <= days:
                    due_soon.append(todo)
        return due_soon
    
    def get_todos_by_category(self) -> Dict[str, List[TodoItem]]:
        """Group todos by category"""
        categories = {}
        for todo in self.todos:
            if todo.category not in categories:
                categories[todo.category] = []
            categories[todo.category].append(todo)
        return categories
    
    def get_stats(self) ->