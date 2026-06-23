def print_pattern_table(n):
    print(f"=== MULTIPLICATION TABLE (1 to {n}) ===")
    print("Columns/Rows highlighting multiples of 3, 5, or 7 with a *\n")
    
    # 1. Nested loops for multiplication tables
    for i in range(1, n + 1):
        row_string = ""
        for j in range(1, n + 1):
            product = i * j
            
            # Check if product is a multiple of 3, 5, or 7
            if product % 3 == 0 or product % 5 == 0 or product % 7 == 0:
                row_string += f"{product}*\t"
            else:
                row_string += f"{product}\t"
        print(row_string)
        
    print(f"\n=== VISUAL TRIANGLE PATTERN FOR N = {n} ===\n")
    # 2. Loop to print a visual triangle pattern based on n
    for i in range(1, n + 1):
        print("*" * i)

# --- Main Program Testing ---
if __name__ == "__main__":
    print("Executing Pattern and Tables for N = 10")
    print("=" * 40)
    print_pattern_table(10)
    
    print("\n" + "="*50 + "\n")
    
    print("Executing Pattern and Tables for N = 15")
    print("=" * 40)
    print_pattern_table(15)