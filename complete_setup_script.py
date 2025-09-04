#!/usr/bin/env python3
"""
Complete Automation Setup Script
Sets up the entire Jira → Replit → GitHub automation pipeline

This script:
1. Validates all required environment variables
2. Sets up GitHub webhooks automatically
3. Tests the automation system
4. Provides complete configuration guide
5. Validates the entire workflow
"""

import os
import requests
import json
import subprocess
from datetime import datetime
import time

class AutomationSetup:
    def __init__(self):
        self.repl_url = os.getenv('REPL_URL', 'your-repl-url')
        self.required_secrets = {
            'OPENAI_API_KEY': 'OpenAI API key for AI-powered code generation',
            'GITHUB_TOKEN': 'GitHub Personal Access Token with repo permissions',
            'GITHUB_OWNER': 'Your GitHub username or organization',
            'GITHUB_REPO': 'Repository name for your project',
            'GITHUB_WEBHOOK_SECRET': 'Secret for GitHub webhook verification',
            'JIRA_WEBHOOK_SECRET': 'Secret for Jira webhook verification',
            'REPL_URL': 'Your Replit workspace URL'
        }
        
    def display_banner(self):
        """Display setup banner"""
        print("🚀 COMPLETE AUTOMATION SETUP")
        print("=" * 70)
        print("Setting up: Jira → AI Analysis → Code → GitHub → Deploy")
        print("=" * 70)
        
    def check_environment_variables(self):
        """Check and validate all required environment variables"""
        print("\n🔧 ENVIRONMENT VARIABLES CHECK")
        print("-" * 40)
        
        missing_vars = []
        for var, description in self.required_secrets.items():
            value = os.getenv(var)
            if value:
                # Mask sensitive values
                display_value = value if var in ['GITHUB_OWNER', 'GITHUB_REPO', 'REPL_URL'] else '[SET]'
                print(f"✅ {var}: {display_value}")
            else:
                print(f"❌ {var}: NOT SET")
                missing_vars.append((var, description))
        
        if missing_vars:
            print(f"\n❌ {len(missing_vars)} required environment variables are missing:")
            print("\n📋 Add these to your Replit Secrets:")
            for var, desc in missing_vars:
                print(f"   {var}: {desc}")
            
            print("\n🔑 Setup Instructions:")
            print("1. Go to your Replit project")
            print("2. Click on 'Secrets' tab in the left sidebar")
            print("3. Add each missing variable with appropriate values")
            print("\n📖 Detailed Setup Guide:")
            self.display_detailed_setup_guide()
            return False
        
        print("✅ All environment variables are configured!")
        return True
    
    def display_detailed_setup_guide(self):
        """Display detailed setup instructions"""
        print("\n📖 DETAILED SETUP GUIDE")
        print("=" * 50)
        
        print("\n🔑 OpenAI API Key (OPENAI_API_KEY):")
        print("   1. Go to https://platform.openai.com/api-keys")
        print("   2. Click 'Create new secret key'")
        print("   3. Copy the key and add as OPENAI_API_KEY in Replit Secrets")
        
        print("\n🔑 GitHub Setup:")
        print("   GITHUB_TOKEN:")
        print("   1. Go to GitHub Settings → Developer settings → Personal access tokens")
        print("   2. Generate new token with 'repo' and 'admin:repo_hook' permissions")
        print("   3. Copy token and add as GITHUB_TOKEN")
        print("   ")
        print("   GITHUB_OWNER: Your GitHub username or organization name")
        print("   GITHUB_REPO: Name of your repository")
        print("   GITHUB_WEBHOOK_SECRET: Any random string (e.g., 'mysecret123')")
        
        print("\n🔑 Jira Setup:")
        print("   JIRA_WEBHOOK_SECRET: Any random string (e.g., 'jirasecret456')")
        
        print("\n🔑 Replit URL:")
        print("   REPL_URL: Your Replit workspace URL (e.g., https://your-repl.username.replit.dev)")
    
    def setup_github_webhook(self):
        """Automatically setup GitHub webhook"""
        print("\n🔗 GITHUB WEBHOOK SETUP")
        print("-" * 40)
        
        github_token = os.getenv('GITHUB_TOKEN')
        github_owner = os.getenv('GITHUB_OWNER')
        github_repo = os.getenv('GITHUB_REPO')
        webhook_secret = os.getenv('GITHUB_WEBHOOK_SECRET')
        
        if not all([github_token, github_owner, github_repo]):
            print("❌ GitHub configuration incomplete")
            return False
        
        webhook_url = f"{self.repl_url}/github-webhook"
        api_url = f"https://api.github.com/repos/{github_owner}/{github_repo}/hooks"
        
        headers = {
            "Authorization": f"Bearer {github_token}",
            "Accept": "application/vnd.github.v3+json"
        }
        
        try:
            # Check for existing webhooks
            response = requests.get(api_url, headers=headers, timeout=10)
            if response.status_code == 200:
                webhooks = response.json()
                for webhook in webhooks:
                    if webhook.get('config', {}).get('url') == webhook_url:
                        print(f"✅ GitHub webhook already exists (ID: {webhook['id']})")
                        print(f"   URL: {webhook_url}")
                        return True
            
            # Create new webhook
            webhook_config = {
                "name": "web",
                "active": True,
                "events": ["push", "pull_request", "issues"],
                "config": {
                    "url": webhook_url,
                    "content_type": "json",
                    "insecure_ssl": "0"
                }
            }
            
            if webhook_secret:
                webhook_config["config"]["secret"] = webhook_secret
            
            response = requests.post(api_url, headers=headers, json=webhook_config, timeout=10)
            
            if response.status_code == 201:
                webhook_data = response.json()
                print("✅ GitHub webhook created successfully!")
                print(f"   Webhook ID: {webhook_data['id']}")
                print(f"   URL: {webhook_url}")
                return True
            else:
                print(f"❌ Failed to create webhook: {response.status_code}")
                print(f"   Response: {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Error setting up GitHub webhook: {e}")
            return False
    
    def test_automation_system(self):
        """Comprehensive testing of the automation system"""
        print("\n🧪 AUTOMATION SYSTEM TESTING")
        print("-" * 40)
        
        test_results = {
            'system_status': False,
            'jira_test': False,
            'due_date_feature': False,
            'github_integration': False
        }
        
        # Test 1: System Status
        try:
            print("🔍 Testing system status...")
            response = requests.get(f"{self.repl_url}/automation/status", timeout=10)
            if response.status_code == 200:
                status = response.json()
                print("✅ Automation system is running")
                print(f"   AI Engine: {status['services']['ai_engine']}")
                print(f"   GitHub Integration: {status['services']['github_integration']}")
                test_results['system_status'] = True
            else:
                print(f"❌ System status check failed: {response.status_code}")
        except Exception as e:
            print(f"❌ Cannot reach automation system: {e}")
            print("   Make sure the automation system is running on port 8000")
        
        # Test 2: Jira Automation Test
        try:
            print("\n🎫 Testing Jira automation...")
            response = requests.post(f"{self.repl_url}/test/jira", timeout=15)
            if response.status_code == 200:
                result = response.json()
                print("✅ Jira automation test successful")
                print(f"   Status: {result.get('status')}")
                print(f"   Issue Key: {result.get('issue_key', 'N/A')}")
                
                if result.get('changes_applied'):
                    print("✅ Code changes were applied successfully")
                    test_results['due_date_feature'] = True
                else:
                    print("⚠️ Analysis completed, but no code changes applied")
                
                test_results['jira_test'] = True
            else:
                print(f"❌ Jira test failed: {response.status_code}")
        except Exception as e:
            print(f"❌ Jira test error: {e}")
        
        # Test 3: Due Date Feature Implementation
        try:
            print("\n📅 Testing due date feature implementation...")
            response = requests.get(f"{self.repl_url}/test/implementation/due_date", timeout=10)
            if response.status_code == 200:
                result = response.json()
                print("✅ Due date feature analysis successful")
                print(f"   Feature Type: {result.get('feature_type')}")
                print(f"   Implementation Plan: Available")
                test_results['due_date_feature'] = True
            else:
                print(f"❌ Due date feature test failed: {response.status_code}")
        except Exception as e:
            print(f"❌ Due date feature test error: {e}")
        
        # Test 4: GitHub Integration
        try:
            print("\n🔗 Testing GitHub integration...")
            response = requests.post(f"{self.repl_url}/manual-deploy", 
                                   json={'ticket_key': 'SETUP-TEST', 'message': 'Test deployment'},
                                   timeout=15)
            if response.status_code == 200:
                result = response.json()
                git_result = result.get('git_result', {})
                if git_result.get('status') == 'success':
                    print("✅ GitHub integration working")
                    test_results['github_integration'] = True
                elif git_result.get('status') == 'no_changes':
                    print("✅ GitHub integration working (no changes to commit)")
                    test_results['github_integration'] = True
                else:
                    print(f"⚠️ GitHub integration issue: {git_result.get('message')}")
            else:
                print(f"❌ GitHub integration test failed: {response.status_code}")
        except Exception as e:
            print(f"❌ GitHub integration test error: {e}")
        
        return test_results
    
    def display_jira_setup_instructions(self):
        """Display Jira webhook setup instructions"""
        print("\n🎫 JIRA WEBHOOK SETUP")
        print("-" * 40)
        
        jira_webhook_url = f"{self.repl_url}/jira-webhook"
        
        print("📋 Manual Jira Configuration Required:")
        print(f"   1. Go to your Jira project settings")
        print(f"   2. Navigate to 'System' → 'Webhooks' or 'Project Settings' → 'Webhooks'")
        print(f"   3. Click 'Create webhook'")
        print(f"   4. Configure as follows:")
        print(f"      Name: Replit Automation Webhook")
        print(f"      URL: {jira_webhook_url}")
        print(f"      Events: Issue created, Issue updated")
        print(f"      Secret: {os.getenv('JIRA_WEBHOOK_SECRET', '[SET_IN_SECRETS]')}")
        print(f"   5. Save the webhook")
        
        print("\n🔧 Alternative Jira Setup (if admin access):")
        print("   1. Go to Jira Administration → System → Webhooks")
        print("   2. Create global webhook with same configuration")
    
    def verify_todo_app_integration(self):
        """Verify todo app is properly integrated"""
        print("\n📝 TODO APP INTEGRATION CHECK")
        print("-" * 40)
        
        try:
            # Check if todo_app.py exists
            if os.path.exists('todo_app.py'):
                print("✅ todo_app.py found")
                
                # Check if it can be imported
                try:
                    import todo_app
                    print("✅ todo_app.py can be imported")
                    
                    # Check if TodoManager exists
                    if hasattr(todo_app, 'TodoManager'):
                        print("✅ TodoManager class found")
                        return True
                    else:
                        print("❌ TodoManager class not found")
                        return False
                        
                except Exception as e:
                    print(f"❌ Error importing todo_app.py: {e}")
                    return False
            else:
                print("❌ todo_app.py not found")
                print("   The automation system requires todo_app.py to modify")
                return False
                
        except Exception as e:
            print(f"❌ Error checking todo app: {e}")
            return False
    
    def create_sample_jira_tickets(self):
        """Provide sample Jira ticket configurations"""
        print("\n🎫 SAMPLE JIRA TICKETS FOR TESTING")
        print("-" * 50)
        
        samples = [
            {
                "title": "Add due date feature to todo items",
                "description": "Users should be able to set due dates for their todo items. The system should highlight overdue tasks in red and provide filtering options to show only overdue items.",
                "type": "Feature",
                "priority": "High"
            },
            {
                "title": "Add category tags to organize todos",
                "description": "Allow users to add category tags to todos for better organization. Support categories like 'Work', 'Personal', 'Shopping', 'Health', etc. Users should be able to filter todos by category.",
                "type": "Feature", 
                "priority": "Medium"
            },
            {
                "title": "Implement search functionality for todos",
                "description": "Add a search bar that allows users to search through their todos by title, description, or tags. Include filters for completed/incomplete status.",
                "type": "Enhancement",
                "priority": "Medium"
            },
            {
                "title": "Fix todo completion toggle not working",
                "description": "The checkbox to mark todos as complete/incomplete is not responding correctly. Sometimes requires multiple clicks.",
                "type": "Bug",
                "priority": "High"
            }
        ]
        
        print("📋 Create these tickets in your Jira project to test automation:")
        print("")
        
        for i, ticket in enumerate(samples, 1):
            print(f"🎫 Sample Ticket {i}:")
            print(f"   Summary: {ticket['title']}")
            print(f"   Description: {ticket['description']}")
            print(f"   Issue Type: {ticket['type']}")
            print(f"   Priority: {ticket['priority']}")
            print("")
    
    def display_workflow_summary(self):
        """Display complete workflow and next steps"""
        print("\n🎉 AUTOMATION WORKFLOW READY")
        print("=" * 60)
        
        print("\n🔄 Complete Automation Pipeline:")
        print("   1. 🎫 Create Jira ticket → Webhook triggered")
        print("   2. 🤖 AI analyzes ticket → Determines implementation")
        print("   3. 🔧 Code changes applied → Features implemented")
        print("   4. 📤 Git commit & push → Changes to GitHub")
        print("   5. 🚀 Auto-deployment → Live on Replit")
        print("   6. ✅ Feature available → Users can test")
        
        print(f"\n🔗 System URLs:")
        print(f"   📊 Automation Dashboard: {self.repl_url}/")
        print(f"   📝 Todo App: http://localhost:5000 (if running separately)")
        print(f"   🎫 Jira Webhook: {self.repl_url}/jira-webhook")
        print(f"   🔗 GitHub Webhook: {self.repl_url}/github-webhook")
        print(f"   📊 System Status: {self.repl_url}/automation/status")
        
        print("\n🎯 Supported Automatic Implementations:")
        print("   ✅ Due dates with overdue highlighting")
        print("   ✅ Category/tag system for todos") 
        print("   ✅ Priority level enhancements")
        print("   ✅ Search and filter functionality")
        print("   ✅ UI improvements and styling")
        print("   ✅ Bug fixes with AI assistance")
        
        print("\n🚦 Next Steps:")
        print("   1. Start the automation system: python unified_automation_fixed.py")
        print("   2. (Optional) Start todo app separately: python todo_app.py")
        print("   3. Configure Jira webhook using the instructions above")
        print("   4. Create a test Jira ticket")
        print("   5. Watch the automation magic happen!")
        
        print("\n💡 Pro Tips:")
        print("   • Use descriptive ticket summaries for better AI analysis")
        print("   • Include implementation details in ticket descriptions")
        print("   • Check the automation dashboard for real-time status")
        print("   • Monitor the automation.log file for detailed logs")
    
    def run_setup(self):
        """Run the complete setup process"""
        self.display_banner()
        
        # Step 1: Check environment variables
        if not self.check_environment_variables():
            print("\n❌ Setup cannot continue without required environment variables")
            print("Please configure the missing variables and run setup again.")
            return False
        
        # Step 2: Verify todo app integration
        if not self.verify_todo_app_integration():
            print("\n❌ Todo app integration check failed")
            print("Please ensure todo_app.py exists and is properly configured")
            return False
        
        # Step 3: Setup GitHub webhook
        github_success = self.setup_github_webhook()
        
        # Step 4: Test automation system (if it's running)
        print("\n🔄 Checking if automation system is running...")
        try:
            response = requests.get(f"{self.repl_url}/health", timeout=5)
            if response.status_code == 200:
                print("✅ Automation system is running")
                test_results = self.test_automation_system()
                
                # Summary of test results
                passed_tests = sum(test_results.values())
                total_tests = len(test_results)
                print(f"\n📊 Test Results: {passed_tests}/{total_tests} tests passed")
                
                if passed_tests == total_tests:
                    print("🎉 All tests passed! System is fully operational")
                elif passed_tests >= total_tests * 0.75:
                    print("✅ System is mostly operational with minor issues")
                else:
                    print("⚠️ System has some issues that need attention")
            else:
                print("❌ Automation system is not responding")
                print("Please start it with: python unified_automation_fixed.py")
        except Exception:
            print("❌ Automation system is not running")
            print("Please start it with: python unified_automation_fixed.py")
        
        # Step 5: Display Jira setup instructions
        self.display_jira_setup_instructions()
        
        # Step 6: Show sample tickets
        self.create_sample_jira_tickets()
        
        # Step 7: Display workflow summary
        self.display_workflow_summary()
        
        print("\n" + "=" * 60)
        if github_success:
            print("🎉 SETUP COMPLETED SUCCESSFULLY!")
            print("Your Jira → AI → Code → GitHub → Deploy pipeline is ready!")
        else:
            print("⚠️ SETUP COMPLETED WITH WARNINGS")
            print("GitHub webhook setup failed, but other components are ready")
        print("=" * 60)
        
        return True

def main():
    """Main setup function"""
    setup = AutomationSetup()
    
    try:
        success = setup.run_setup()
        if success:
            print("\n🚀 Ready to automate! Create your first Jira ticket to see the magic!")
        else:
            print("\n🔧 Please complete the setup requirements and try again")
    except KeyboardInterrupt:
        print("\n\n⏹️ Setup interrupted by user")
    except Exception as e:
        print(f"\n❌ Setup failed with error: {e}")
        print("Please check your configuration and try again")

if __name__ == "__main__":
    main()