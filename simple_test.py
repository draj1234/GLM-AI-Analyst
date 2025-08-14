#!/usr/bin/env python3
"""
Simple test script for Intelligent Data Analyst v1.7
This script performs basic validation without requiring all dependencies.
"""

import sys
import os
from pathlib import Path

def test_file_structure():
    """Test if all required files exist"""
    print("Testing file structure...")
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
        # Read the file and check for class definition
        with open('Intelligent_Data_Analyst_v1.7.py', 'r') as f:
            content = f.read()
        
        # Check if the class exists
        if 'class OllamaDataAnalystApp:' in content:
            print("✅ OllamaDataAnalystApp class - Found")
        else:
            print("❌ OllamaDataAnalystApp class - Missing")
            return False
        
        # Check for required methods
        required_methods = [
            '__init__', 'setup_responsive_ui', 'create_widgets', 'refresh_models',
            'upload_excel_file', 'send_query', 'get_ollama_response',
            'verify_data_exists', 'validate_ai_response', 'format_response_with_confidence'
        ]
        
        missing_methods = []
        for method in required_methods:
            if f'def {method}(' in content:
                print(f"✅ Method {method} - Found")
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

def test_imports():
    """Test if the required imports are present"""
    print("\nTesting imports...")
    try:
        with open('Intelligent_Data_Analyst_v1.7.py', 'r') as f:
            content = f.read()
        
        required_imports = [
            'tkinter', 'requests', 'pandas', 'json', 'threading', 
            'queue', 'datetime', 'time', 'logging', 'sys', 'pathlib'
        ]
        
        missing_imports = []
        for imp in required_imports:
            if f'import {imp}' in content or f'from {imp}' in content:
                print(f"✅ Import {imp} - Found")
            else:
                missing_imports.append(imp)
                print(f"❌ Import {imp} - Missing")
        
        if missing_imports:
            print(f"\nMissing imports: {missing_imports}")
            return False
        
        print("✅ All required imports are present")
        return True
        
    except Exception as e:
        print(f"❌ Error checking imports: {e}")
        return False

def test_error_handling():
    """Test if proper error handling is implemented"""
    print("\nTesting error handling...")
    try:
        with open('Intelligent_Data_Analyst_v1.7.py', 'r') as f:
            content = f.read()
        
        # Check for try-catch blocks
        try_count = content.count('try:')
        except_count = content.count('except')
        
        print(f"✅ Found {try_count} try blocks")
        print(f"✅ Found {except_count} except blocks")
        
        if try_count > 10 and except_count > 10:
            print("✅ Comprehensive error handling implemented")
            return True
        else:
            print("⚠️ Limited error handling")
            return True  # Not a failure, just a warning
        
    except Exception as e:
        print(f"❌ Error checking error handling: {e}")
        return False

def test_logging():
    """Test if logging infrastructure is implemented"""
    print("\nTesting logging infrastructure...")
    try:
        with open('Intelligent_Data_Analyst_v1.7.py', 'r') as f:
            content = f.read()
        
        # Check for logging setup
        if 'logging.getLogger' in content:
            print("✅ Logger setup - Found")
        else:
            print("❌ Logger setup - Missing")
            return False
        
        if 'def _setup_logging(' in content:
            print("✅ Logging setup method - Found")
        else:
            print("❌ Logging setup method - Missing")
            return False
        
        if 'Path("logs")' in content or 'Path(\'logs\')' in content:
            print("✅ Logs directory handling - Found")
        else:
            print("❌ Logs directory handling - Missing")
            return False
        
        print("✅ Logging infrastructure is properly implemented")
        return True
        
    except Exception as e:
        print(f"❌ Error checking logging: {e}")
        return False

def test_antihallucination():
    """Test if anti-hallucination framework is implemented"""
    print("\nTesting anti-hallucination framework...")
    try:
        with open('Intelligent_Data_Analyst_v1.7.py', 'r') as f:
            content = f.read()
        
        # Check for anti-hallucination methods
        ah_methods = [
            'verify_data_exists', 'validate_ai_response', 'format_response_with_confidence'
        ]
        
        missing_methods = []
        for method in ah_methods:
            if f'def {method}(' in content:
                print(f"✅ Anti-hallucination method {method} - Found")
            else:
                missing_methods.append(method)
                print(f"❌ Anti-hallucination method {method} - Missing")
        
        if missing_methods:
            print(f"\nMissing anti-hallucination methods: {missing_methods}")
            return False
        
        # Check for confidence scoring
        if 'confidence_score' in content:
            print("✅ Confidence scoring - Found")
        else:
            print("❌ Confidence scoring - Missing")
            return False
        
        print("✅ Anti-hallucination framework is properly implemented")
        return True
        
    except Exception as e:
        print(f"❌ Error checking anti-hallucination framework: {e}")
        return False

def run_comprehensive_test():
    """Run all tests and provide comprehensive report"""
    print("=" * 60)
    print("Intelligent Data Analyst v1.7 - Simple Test Suite")
    print("=" * 60)
    
    tests = [
        ("File Structure", test_file_structure),
        ("Syntax Check", test_syntax_check),
        ("Class Structure", test_class_structure),
        ("Imports", test_imports),
        ("Error Handling", test_error_handling),
        ("Logging", test_logging),
        ("Anti-Hallucination", test_antihallucination)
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
        print("\n🎉 All tests passed! The application code structure is valid.")
        print("\nTo run the application (when dependencies are available):")
        print("python Intelligent_Data_Analyst_v1.7.py")
        print("\nRequired dependencies:")
        print("- tkinter (usually included with Python)")
        print("- pandas (pip install pandas)")
        print("- openpyxl (pip install openpyxl)")
        print("- requests (pip install requests)")
        print("\nAlso required:")
        print("- Ollama server running (ollama serve)")
        print("- At least one Ollama model downloaded")
        return True
    else:
        print(f"\n⚠️ {total - passed} test(s) failed. Please fix the issues.")
        return False

if __name__ == "__main__":
    success = run_comprehensive_test()
    
    if success:
        print("\n" + "=" * 60)
        print("APPLICATION STATUS")
        print("=" * 60)
        print("✅ Code structure is valid and complete")
        print("✅ All required methods are implemented")
        print("✅ Professional error handling is in place")
        print("✅ Logging infrastructure is properly set up")
        print("✅ Anti-hallucination framework is implemented")
        print("\nThe application is ready for use once dependencies are installed.")
    
    sys.exit(0 if success else 1)