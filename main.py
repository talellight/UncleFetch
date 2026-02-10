#!/usr/bin/env python3

def print_lambda_logo():
    """Display a cool Lambda logo in ASCII art"""
    
    logo = """
    
╔════════════════════════════════════════╗
║                                        ║
║       ⚡ LAMBDA TERMINAL TOOL ⚡       ║
║                                        ║
╚════════════════════════════════════════╝

        λ λ λ λ λ λ λ λ λ λ λ λ
       λ                         λ
      λ                           λ
     λ          Lambda             λ
    λ            (λ)              λ
     λ                           λ
      λ                         λ
       λ λ λ λ λ λ λ λ λ λ λ λ

        The Functional Way™

╔═════════��══════════════════════════════╗
║   Type 'python main.py' to see this!   ║
╚════════════════════════════════════════╝
    """
    
    print(logo)

def main():
    """Main entry point"""
    print_lambda_logo()

if __name__ == "__main__":
    main()
