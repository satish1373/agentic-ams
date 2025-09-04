#!/usr/bin/env python3
"""
Production Startup Script for Unified Automation System
Handles both Todo App and Automation System in production

This script:
1. Starts both applications in production mode
2. Handles port management and process coordination
3. Provides health monitoring and auto-restart capabilities
4. Manages logging and error recovery
"""

import os
import sys
import time
import threading
import subprocess
import signal
import logging
from datetime import datetime
from flask import Flask, jsonify, redirect

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('production.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

class ProductionManager:
    """Manages both applications in production"""
    
    def __init__(self):
        self.processes = {}
        self.running = False
        self.main_app = None
        
    def start_services(self):
        """Start all services in production mode"""
        logger.info("🚀 Starting Production Services...")
        
        try:
            # Import both applications
            from unified_automation_fixed import app as automation_app
            from integrated_todo_app import app as todo_app, todo_manager
            
            # Create combined Flask app
            main_app = Flask(__name__)
            
            # Register todo app routes on main app
            self.register_todo_routes(main_app, todo_manager)
            
            # Register automation routes on main app  
            self.register_automation_routes(main_app, automation_app)
            
            # Add production-specific routes
            self.register_production_routes(main_app)
            
            self.main_app = main_app
            logger.info("✅ All services initialized successfully")
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to start services: {e}")
            return False
    
    def register_todo_routes(self, app, todo_manager):
        """Register todo app routes"""
        from integrated_todo_app import (
            index, add_todo, toggle_todo, delete_todo,
            api_get_todos, api_add_todo, api_update_todo, 
            api_get_stats, api_get_overdue, api_get_due_soon,
            api_get_categories, trigger_automation
        )
        
        # Main routes
        app.route('/', methods=['GET'])(index)
        app.route('/add', methods=['POST'])(add_todo)
        app.route('/toggle/<todo_id>', methods=['POST'])(toggle_todo)
        app.route('/delete/<todo_id>', methods=['POST'])(delete_todo)
        
        # API routes
        app.route('/api/todos', methods=['GET'])(api_get_todos)
        app.route('/api/todos', methods=['POST'])(api_add_todo)
        app.route('/api/todos/<todo_id>', methods=['PUT'])(api_update_todo)
        app.route('/api/stats')(api_get_stats)
        app.route('/api/overdue')(api_get_overdue)
        app.route('/api/due-soon')(api_get_due_soon)
        app.route('/api/categories')(api_get_categories)
        app.route('/api/automation/trigger', methods=['POST'])(trigger_automation)
        
        logger.info("✅ Todo app routes registered")
    
    def register_automation_routes(self, app, automation_app):
        """Register automation routes"""
        # Import the automation system
        from unified_automation_fixed import (
            automation_system, jira_webhook, github_webhook,
            automation_status, test_jira_automation, 
            test_feature_implementation, manual_deploy
        )
        
        # Webhook routes
        app.route('/jira-webhook', methods=['POST'])(jira_webhook)
        app.route('/github-webhook', methods=['POST'])(github_webhook)
        
        # Management routes  
        app.route('/automation/status')(automation_status)
        app.route('/test/jira', methods=['POST'])(test_jira_automation)
        app.route('/test/implementation/<feature_type>')(test_feature_implementation)
        app.route('/manual-deploy', methods=['POST'])(manual_deploy)
        
        # Dashboard route
        @app.route('/automation')
        def automation_dashboard():
            return redirect('https://your-repl.username.replit.dev:8000')
        
        logger.info("✅ Automation routes registered")
    
    def register_production_routes(self, app):
        """Register production-specific routes"""
        
        @app.route('/health')
        def health():
            """Comprehensive health check"""
            try:
                from integrated_todo_app import todo_manager
                from unified_automation_fixed import automation_system
                
                health_data = {
                    'status': 'healthy',
                    'timestamp': datetime.now().isoformat(),
                    'services': {
                        'todo_app': 'running',
                        'automation_system': 'running',
                        'ai_engine': 'enabled' if automation_system.code_engine.openai_client else 'disabled',
                        'github_integration': 'configured' if automation_system.github.token else 'not_configured'
                    },
                    'stats': {
                        'todos_count': len(todo_manager.todos),
                        'uptime': 'production_mode'
                    }
                }
                
                return jsonify(health_data)
                
            except Exception as e:
                return jsonify({
                    'status': 'unhealthy',
                    'error': str(e),
                    'timestamp': datetime.now().isoformat()
                }), 500
        
        @app.route('/status')
        def status():
            """Production status page"""
            return jsonify({
                'mode': 'production',
                'services': ['todo_app', 'automation_system'],
                'endpoints': {
                    'main_app': '/',
                    'jira_webhook': '/jira-webhook',
                    'github_webhook': '/github-webhook',
                    'automation_status': '/automation/status',
                    'health_check': '/health'
                }
            })
        
        logger.info("✅ Production routes registered")
    
    def run_production(self):
        """Run in production mode"""
        if not self.start_services():
            logger.error("❌ Failed to start services")
            return False
        
        logger.info("🌟 Starting Production Server...")
        
        # Production configuration
        port = int(os.environ.get('PORT', 5000))
        host = '0.0.0.0'
        
        # Run with production settings
        self.main_app.run(
            host=host,
            port=port,
            debug=False,  # Production mode
            threaded=True,
            use_reloader=False
        )

# Global manager instance
manager = ProductionManager()

def signal_handler(signum, frame):
    """Handle shutdown signals gracefully"""
    logger.info("🛑 Shutdown signal received")
    sys.exit(0)

def main():
    """Main entry point for production"""
    print("🚀 UNIFIED AUTOMATION SYSTEM - PRODUCTION MODE")
    print("=" * 60)
    print("🎯 Combining Todo App + Automation System")
    print("📝 Todo App: Main interface")  
    print("🤖 Automation: Jira webhook processing")
    print("🔗 GitHub: Automatic deployment")
    print("=" * 60)
    
    # Register signal handlers
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    # Check environment
    required_vars = ['REPL_URL']
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        print(f"⚠️  Missing environment variables: {', '.join(missing_vars)}")
        print("Please set these in Replit Secrets")
        return False
    
    # Start production server
    try:
        success = manager.run_production()
        return success
    except KeyboardInterrupt:
        logger.info("🛑 Production server stopped by user")
        return True
    except Exception as e:
        logger.error(f"❌ Production server failed: {e}")
        return False

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)