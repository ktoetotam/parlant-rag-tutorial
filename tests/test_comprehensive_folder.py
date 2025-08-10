#!/usr/bin/env python3
"""
Comprehensive test for PDF folder processing.
Creates a test folder structure with various file types.
"""

from my_rag import load_papers_from_directory, get_collection_info, clear_collection
import tempfile
import os
from pathlib import Path
import shutil

def create_comprehensive_test_folder():
    """Create a test folder with various file types and nested structure."""
    # Create a temporary directory
    temp_dir = Path(tempfile.mkdtemp())
    
    # Create main folder files
    (temp_dir / "paper1.txt").write_text("""
    This is the first research paper about machine learning.
    It discusses various algorithms and their applications.
    """)
    
    (temp_dir / "paper2.TXT").write_text("""
    This is another research paper with uppercase extension.
    It covers deep learning and neural networks.
    """)
    
    # Create a subfolder with more files
    subfolder = temp_dir / "research_papers"
    subfolder.mkdir()
    
    (subfolder / "deep_learning.txt").write_text("""
    Advanced deep learning techniques and methodologies.
    This paper explores convolutional neural networks.
    """)
    
    # Create another nested folder
    nested_folder = subfolder / "2024_papers"
    nested_folder.mkdir()
    
    (nested_folder / "transformer_models.txt").write_text("""
    This paper discusses transformer architecture and attention mechanisms.
    It provides insights into natural language processing.
    """)
    
    # Create some non-supported files (should be ignored)
    (temp_dir / "readme.md").write_text("This markdown file should be ignored")
    (temp_dir / "data.csv").write_text("csv,file,should,be,ignored")
    
    print(f"Created comprehensive test folder: {temp_dir}")
    print("Structure:")
    for item in temp_dir.rglob("*"):
        if item.is_file():
            relative = item.relative_to(temp_dir)
            print(f"  {relative}")
    
    return str(temp_dir)

def test_comprehensive_folder_processing():
    """Test both recursive and non-recursive folder processing."""
    print("🧪 Testing comprehensive folder processing...")
    
    # Clear existing collection
    print("\n1. Clearing existing collection...")
    clear_collection()
    
    # Create test folder structure
    print("\n2. Creating test folder structure...")
    test_folder = create_comprehensive_test_folder()
    
    # Test non-recursive processing
    print(f"\n3. Testing NON-RECURSIVE processing of: {test_folder}")
    load_papers_from_directory(test_folder, recursive=False)
    
    print("\n4. Collection state after non-recursive:")
    get_collection_info()
    
    # Clear and test recursive processing
    print("\n5. Clearing collection for recursive test...")
    clear_collection()
    
    print(f"\n6. Testing RECURSIVE processing of: {test_folder}")
    load_papers_from_directory(test_folder, recursive=True)
    
    print("\n7. Final collection state after recursive:")
    get_collection_info()
    
    # Clean up
    shutil.rmtree(test_folder)
    print(f"\n8. ✅ Test completed and cleaned up: {test_folder}")

if __name__ == "__main__":
    test_comprehensive_folder_processing()
