#!/usr/bin/env python3
"""
Test script for Intelligent Data Analyst v1.7
This script performs basic validation of the application functionality.
"""

import sys
import os
import time
import subprocess
import threading
from pathlib import Path

def test_dependencies():
    """Test if all required dependencies are available"""
    print("Testing dependencies...")
    required_packages = ['pandas', 'openpyxl', 'requests', 'tkinter']
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'tkinter':
                import tkinter
                print(f"✅ {package} - Available")
            else:
                __import__(package)
                print(f"✅ {package} - Available")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} - Missing")
    
    if missing_packages:
        print(f"\nMissing packages: {missing_packages}")
        print("Please install missing packages with: pip install " + " ".join(missing_packages))
        return False
    
    return True

def test_file_structure():
    """Test if all required files exist"""
    print("\nTesting file structure...")
    required_files = [
        'Intelligent_Data_Analyst_v1.7.py',
        'requirements.txt'
    ]
    
    missing_files = []
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file} - Exists")
        else:
            missing_files.append(file)
            print(f"❌ {file} - Missing")
    
    if missing_files:
        print(f"\nMissing files: {missing_files}")
        return False
    
    return True

def test_syntax_check():
    """Test if the main application file has valid Python syntax"""
    print("\nTesting Python syntax...")
    try:
        with open('Intelligent_Data_Analyst_v1.7.py', 'r') as f:
            content = f.read()
        
        # Try to compile the code
        compile(content, 'Intelligent_Data_Analyst_v1.7.py', 'exec')
        print("✅ Python syntax is valid")
        return True
    except SyntaxError as e:
        print(f"❌ Syntax error: {e}")
        return False
    except Exception as e:
        print(f"❌ Error reading file: {e}")
        return False

def test_class_structure():
    """Test if the main application class is properly defined"""
    print("\nTesting class structure...")
    try:
        # Import the module to check class structure
        sys.path.insert(0, '.')
        from Intelligent_Data_Analyst_v1_7 import OllamaDataAnalystApp
        
        # Check if the class exists and has required methods
        required_methods = [
            '__init__', 'setup_responsive_ui', 'create_widgets', 'refresh_models',
            'upload_excel_file', 'send_query', 'get_ollama_response',
            'verify_data_exists', 'validate_ai_response', 'format_response_with_confidence'
        ]
        
        missing_methods = []
        for method in required_methods:
            if hasattr(OllamaDataAnalystApp, method):
                print(f"✅ Method {method} - Exists")
            else:
                missing_methods.append(method)
                print(f"❌ Method {method} - Missing")
        
        if missing_methods:
            print(f"\nMissing methods: {missing_methods}")
            return False
        
        print("✅ Class structure is valid")
        return True
        
    except Exception as e:
        print(f"❌ Error checking class structure: {e}")
        return False

def test_ollama_connection():
    """Test if Ollama server is accessible"""
    print("\nTesting Ollama server connection...")
    try:
        import requests
        
        # Try to connect to Ollama server
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            model_count = len(data.get('models', []))
            print(f"✅ Ollama server is running - {model_count} models available")
            return True
        else:
            print(f"⚠️ Ollama server responded with status: {response.status_code}")
            print("Note: The application will work but you need to start Ollama server")
            return True
            
    except requests.exceptions.ConnectionError:
        print("⚠️ Ollama server is not running or not accessible")
        print("Note: The application will work but you need to start Ollama server first")
        print("Start Ollama with: ollama serve")
        return True
    except Exception as e:
        print(f"❌ Error testing Ollama connection: {e}")
        return False

def test_logs_directory():
    """Test if logs directory can be created"""
    print("\nTesting logs directory creation...")
    try:
        logs_dir = Path("logs")
        logs_dir.mkdir(exist_ok=True)
        
        if logs_dir.exists():
            print("✅ Logs directory can be created")
            return True
        else:
            print("❌ Failed to create logs directory")
            return False
            
    except Exception as e:
        print(f"❌ Error creating logs directory: {e}")
        return False

def run_comprehensive_test():
    """Run all tests and provide comprehensive report"""
    print("=" * 60)
    print("Intelligent Data Analyst v1.7 - Comprehensive Test Suite")
    print("=" * 60)
    
    tests = [
        ("Dependencies", test_dependencies),
        ("File Structure", test_file_structure),
        ("Syntax Check", test_syntax_check),
        ("Class Structure", test_class_structure),
        ("Ollama Connection", test_ollama_connection),
        ("Logs Directory", test_logs_directory)
    ]
    
    results = {}
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        results[test_name] = test_func()
    
    # Print summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:.<30} {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! The application is ready to use.")
        print("\nTo run the application:")
        print("python Intelligent_Data_Analyst_v1.7.py")
        print("\nMake sure Ollama server is running:")
        print("ollama serve")
        return True
    else:
        print(f"\n⚠️ {total - passed} test(s) failed. Please fix the issues before running.")
        return False

def create_sample_excel_file():
    """Create a sample Excel file for testing"""
    print("\nCreating sample Excel file for testing...")
    try:
        import pandas as pd
        
        # Create sample data
        data = {
            'Employee ID': [1, 2, 3, 4, 5],
            'Name': ['John Doe', 'Jane Smith', 'Bob Johnson', 'Alice Brown', 'Charlie Wilson'],
            'Department': ['IT', 'HR', 'Finance', 'IT', 'Marketing'],
            'Salary': [75000, 65000, 80000, 72000, 68000],
            'Join Date': ['2023-01-15', '2022-03-20', '2023-06-10', '2022-11-05', '2023-02-28']
        }
        
        df = pd.DataFrame(data)
        df.to_excel('sample_employee_data.xlsx', index=False)
        
        print("✅ Sample Excel file 'sample_employee_data.xlsx' created successfully")
        return True
        
    except Exception as e:
        print(f"❌ Error creating sample Excel file: {e}")
        return False

if __name__ == "__main__":
    # Run comprehensive tests
    success = run_comprehensive_test()
    
    if success:
        # Create sample Excel file for testing
        create_sample_excel_file()
        
        print("\n" + "=" * 60)
        print("NEXT STEPS")
        print("=" * 60)
        print("1. Start Ollama server (if not running):")
        print("   ollama serve")
        print("\n2. Run the application:")
        print("   python Intelligent_Data_Analyst_v1.7.py")
        print("\n3. Test with the sample Excel file:")
        print("   - Upload 'sample_employee_data.xlsx'")
        print("   - Ask questions like: 'What departments are there?'")
        print("   - Try: 'Show me employees in IT department'")
        
    sys.exit(0 if success else 1)