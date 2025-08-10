#!/usr/bin/env python3
"""
Simple chat interface for your PDF papers using the RAG system.
Usage: python chat_with_papers.py
"""

from my_rag import retrieve_topk, get_collection_info
import sys

def chat_interface():
    """Simple command-line chat interface."""
    print("🤖 PDF Papers Chat Interface")
    print("=" * 50)
    
    # Show collection info
    print("📚 Your document collection:")
    get_collection_info()
    print()
    
    print("💬 You can now ask questions about your papers!")
    print("💡 Try questions like:")
    print("   - What are transformers?")
    print("   - Tell me about attention mechanisms")
    print("   - What are the main findings?")
    print("   - How do neural networks work?")
    print("\n🔹 Type 'quit' to exit")
    print("-" * 50)
    
    while True:
        try:
            # Get user input
            question = input("\n🤔 Your question: ").strip()
            
            if question.lower() in ['quit', 'exit', 'bye']:
                print("👋 Goodbye!")
                break
                
            if not question:
                print("❓ Please enter a question.")
                continue
            
            # Search for relevant snippets
            print(f"\n🔍 Searching for: '{question}'")
            results = retrieve_topk(question, k=3)
            
            if not results:
                print("😔 No relevant information found in your papers.")
                continue
            
            # Display results
            print(f"\n📋 Found {len(results)} relevant snippets:")
            print("=" * 60)
            
            for i, result in enumerate(results, 1):
                source = result["source"].split("/")[-1] if "/" in result["source"] else result["source"]
                text = result["text"]
                
                # Truncate long text
                if len(text) > 400:
                    text = text[:400] + "..."
                
                print(f"\n{i}. 📄 Source: {source}")
                print(f"   📝 Content: {text}")
                print("-" * 40)
            
            # Ask if user wants more details
            more = input("\n❓ Want to see more results? (y/n): ").strip().lower()
            if more == 'y':
                extended_results = retrieve_topk(question, k=8)
                for i, result in enumerate(extended_results[3:], 4):
                    if i > len(extended_results):
                        break
                    source = result["source"].split("/")[-1] if "/" in result["source"] else result["source"]
                    text = result["text"][:300] + "..." if len(result["text"]) > 300 else result["text"]
                    print(f"\n{i}. 📄 {source}")
                    print(f"   📝 {text}")
                    print("-" * 30)
                    
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            continue

if __name__ == "__main__":
    try:
        chat_interface()
    except Exception as e:
        print(f"❌ Failed to start chat interface: {e}")
        sys.exit(1)
