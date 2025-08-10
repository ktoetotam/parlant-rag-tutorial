#!/usr/bin/env python3
"""
Document Management Utility for AI Research Agent
"""
import sys
import os
import argparse

# Add src directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, 'src')
sys.path.insert(0, src_dir)

from my_rag import (
    add_paper, 
    load_papers_from_directory, 
    get_collection_info, 
    clear_collection,
    retrieve_topk
)

def main():
    parser = argparse.ArgumentParser(description='Manage documents in AI Research Agent')
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Add single document
    add_parser = subparsers.add_parser('add', help='Add a single document')
    add_parser.add_argument('file_path', help='Path to the document file')
    add_parser.add_argument('--source', help='Source identifier (defaults to filename)')
    
    # Load directory
    load_parser = subparsers.add_parser('load', help='Load documents from directory')
    load_parser.add_argument('directory', help='Path to directory containing documents')
    load_parser.add_argument('--recursive', action='store_true', help='Load recursively')
    
    # Search
    search_parser = subparsers.add_parser('search', help='Search documents')
    search_parser.add_argument('query', help='Search query')
    search_parser.add_argument('--top-k', type=int, default=5, help='Number of results')
    
    # Info
    info_parser = subparsers.add_parser('info', help='Show collection information')
    
    # Clear
    clear_parser = subparsers.add_parser('clear', help='Clear all documents')
    clear_parser.add_argument('--confirm', action='store_true', 
                             help='Confirm deletion (required)')
    
    args = parser.parse_args()
    
    if args.command == 'add':
        if not os.path.exists(args.file_path):
            print(f"❌ File not found: {args.file_path}")
            return
        
        source = args.source or os.path.basename(args.file_path)
        
        if args.file_path.endswith('.pdf'):
            from my_rag import extract_text_from_pdf
            text = extract_text_from_pdf(args.file_path)
            if text:
                add_paper(text, source)
                print(f"✅ Added PDF: {source}")
            else:
                print(f"❌ Failed to extract text from PDF: {args.file_path}")
        else:
            try:
                with open(args.file_path, 'r', encoding='utf-8') as f:
                    text = f.read()
                add_paper(text, source)
                print(f"✅ Added document: {source}")
            except Exception as e:
                print(f"❌ Error reading file: {e}")
    
    elif args.command == 'load':
        if not os.path.exists(args.directory):
            print(f"❌ Directory not found: {args.directory}")
            return
        
        try:
            load_papers_from_directory(args.directory, recursive=args.recursive)
            print(f"✅ Loaded documents from: {args.directory}")
        except Exception as e:
            print(f"❌ Error loading directory: {e}")
    
    elif args.command == 'search':
        try:
            results = retrieve_topk(args.query, k=args.top_k)
            if results:
                print(f"🔍 Found {len(results)} results for: {args.query}\n")
                for i, result in enumerate(results, 1):
                    source = result.get('source', 'Unknown')
                    text = result.get('text', '')[:200] + '...' if len(result.get('text', '')) > 200 else result.get('text', '')
                    print(f"{i}. [{source}]")
                    print(f"   {text}\n")
            else:
                print(f"❌ No results found for: {args.query}")
        except Exception as e:
            print(f"❌ Search error: {e}")
    
    elif args.command == 'info':
        try:
            info = get_collection_info()
            print("📊 Collection Information:")
            print(f"   Documents: {info.get('count', 0)}")
            if 'documents' in info:
                sources = set()
                for doc in info['documents']:
                    if 'source' in doc:
                        sources.add(doc['source'])
                print(f"   Unique sources: {len(sources)}")
                if sources:
                    print("   Sources:")
                    for source in sorted(sources):
                        print(f"     - {source}")
        except Exception as e:
            print(f"❌ Error getting info: {e}")
    
    elif args.command == 'clear':
        if not args.confirm:
            print("❌ Use --confirm flag to confirm deletion of all documents")
            return
        
        try:
            clear_collection()
            print("✅ All documents cleared from collection")
        except Exception as e:
            print(f"❌ Error clearing collection: {e}")
    
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
