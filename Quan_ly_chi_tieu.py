import json
import os
from datetime import datetime

# ===== CẤU HÌNH =====
TRANSACTIONS_FILE = "transactions.json"
CATEGORIES_FILE = "categories.json"

# ===== FUNCTIONS LOAD/SAVE DATA =====
def load_transactions():
    """Đọc dữ liệu giao dịch từ file JSON"""
    if os.path.exists(TRANSACTIONS_FILE):
        try:
            with open(TRANSACTIONS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []

def save_transactions(transactions):
    """Lưu dữ liệu giao dịch vào file JSON"""
    with open(TRANSACTIONS_FILE, 'w', encoding='utf-8') as f:
        json.dump(transactions, f, ensure_ascii=False, indent=2)

def load_categories():
    """Đọc danh mục chi tiêu từ file"""
    if os.path.exists(CATEGORIES_FILE):
        try:
            with open(CATEGORIES_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            pass
    
    # Danh mục mặc định
    default_categories = {
        "chi": ["ăn uống", "di chuyển", "giải trí", "học tập", "mua sắm", "khác"],
        "thu": ["lương", "thưởng", "đầu tư", "khác"]
    }
    save_categories(default_categories)
    return default_categories

def save_categories(categories):
    """Lưu danh mục vào file"""
    with open(CATEGORIES_FILE, 'w', encoding='utf-8') as f:
        json.dump(categories, f, ensure_ascii=False, indent=2)

# ===== VALIDATION FUNCTIONS =====
def validate_date(date_str):
    """Kiểm tra ngày hợp lệ (dd-mm-yyyy)"""
    try:
        datetime.strptime(date_str, "%d-%m-%Y")
        return True
    except ValueError:
        return False

def validate_amount(amount_str):
    """Kiểm tra số tiền hợp lệ (phải > 0)"""
    try:
        amount = float(amount_str)
        return amount > 0
    except ValueError:
        return False

def validate_type(trans_type):
    """Kiểm tra loại giao dịch (chi hoặc thu)"""
    return trans_type.lower() in ["chi", "thu"]

# ===== MENU FUNCTIONS =====
def display_menu():
    """Hiển thị menu chính"""
    print("\n" + "="*50)
    print("           QUẢN LÝ CHI TIÊU CÁ NHÂN")
    print("="*50)
    print("1. Thêm giao dịch mới")
    print("2. Xem lịch sử giao dịch")
    print("3. Thống kê tổng quan")
    print("4. Thống kê theo danh mục")
    print("5. Kiểm tra số dư hiện tại")
    print("6. Sửa giao dịch")
    print("7. Xóa giao dịch")
    print("8. Tìm kiếm giao dịch")
    print("9. Xuất báo cáo tháng")
    print("0. Thoát")
    print("="*50)

# ===== CHỨC NĂNG 1: THÊM GIAO DỊCH =====
def add_transaction(transactions, categories):
    """Thêm giao dịch mới"""
    print("\n" + "="*60)
    print("                   THÊM GIAO DỊCH MỚI")
    print("="*60)
    
    # Nhập ngày
    while True:
        date = input("Nhập ngày (dd-mm-yyyy) [Enter = hôm nay]: ").strip()
        if date == "":
            date = datetime.now().strftime("%d-%m-%Y")
            print(f"→ Sử dụng ngày: {date}")
            break
        if validate_date(date):
            break
        print("❌ Ngày không hợp lệ! Vui lòng nhập lại.")
    
    # Nhập loại giao dịch
    while True:
        trans_type = input("Loại giao dịch (chi/thu): ").strip().lower()
        if validate_type(trans_type):
            break
        print("❌ Loại giao dịch không hợp lệ! Chỉ nhập 'chi' hoặc 'thu'.")
    
    # Nhập số tiền
    while True:
        amount_str = input("Số tiền (VNĐ): ").strip()
        if validate_amount(amount_str):
            amount = float(amount_str)
            break
        print("❌ Số tiền nhập vào không hợp lệ!")
    
    # Hiển thị và chọn danh mục
    print(f"\nDanh mục {trans_type.upper()}:")
    cats = categories[trans_type]
    for i, cat in enumerate(cats, 1):
        print(f"  {i}. {cat}")
    
    while True:
        try:
            choice = input(f"Chọn danh mục (1-{len(cats)}): ").strip()
            choice_num = int(choice)
            if 1 <= choice_num <= len(cats):
                category = cats[choice_num - 1]
                break
            print(f"❌ Vui lòng chọn danh mục từ 1 đến {len(cats)}!")
        except ValueError:
            print("❌ Vui lòng nhập đúng yêu cầu!")
    
    # Mô tả
    description = input("Mô tả (Tùy chọn: Enter để bỏ qua): ").strip()
    
    # Tạo ID mới
    new_id = max([t["id"] for t in transactions], default=0) + 1
    
    # Tạo giao dịch mới
    transaction = {
        "id": new_id,
        "date": date,
        "type": trans_type,
        "amount": amount,
        "category": category,
        "description": description
    }
    
    transactions.append(transaction)
    save_transactions(transactions)
    
    print(f"\n✅ Đã thêm giao dịch #{new_id} thành công!")
    print(f"   {trans_type.upper()}: {amount:,.0f} VNĐ - {category}")

# ===== CHỨC NĂNG 2: XEM LỊCH SỬ =====
def view_transactions(transactions):
    """Hiển thị danh sách giao dịch"""
    if not transactions:
        print("\n⚠️  Chưa có giao dịch nào trong hệ thống!")
        return
    
    print("\n" + "="*90)
    print("                               LỊCH SỬ GIAO DỊCH")
    print("="*90)
    print(f"{'ID':<5} | {'Ngày':<13} | {'Loại':<6} | {'Số tiền':>15} | {'Danh mục':<15} | {'Mô tả'}")
    print("-"*90)
    
    for t in sorted(transactions, key=lambda x: x['id'], reverse=True):
        print(f"{t['id']:<5} | {t['date']:<13} | {t['type']:<6} | "
              f"{t['amount']:>15,.0f} | {t['category']:<15} | {t['description'][:20]}")
    
    print("="*90)
    print(f"Tổng số giao dịch: {len(transactions)}")

# ===== CHỨC NĂNG 3: THỐNG KÊ TỔNG QUAN =====
def view_statistics(transactions):
    """Hiển thị thống kê tổng quan"""
    if not transactions:
        print("\n⚠️  Chưa có dữ liệu để thống kê!")
        return
    
    # Tính tổng thu/chi
    total_income = sum(t['amount'] for t in transactions if t['type'] == 'thu')
    total_expense = sum(t['amount'] for t in transactions if t['type'] == 'chi')
    balance = total_income - total_expense
    
    print("\n" + "="*50)
    print("              THỐNG KÊ TỔNG QUAN")
    print("="*50)
    print(f"💰 Tổng thu:       {total_income:>20,.0f} VNĐ")
    print(f"💸 Tổng chi:       {total_expense:>20,.0f} VNĐ")
    print("-"*50)
    print(f"📊 Số dư:          {balance:>20,.0f} VNĐ")
    print("="*50)
    
    # Top 3 danh mục chi nhiều nhất
    expense_by_category = {}
    for t in transactions:
        if t['type'] == 'chi':
            cat = t['category']
            expense_by_category[cat] = expense_by_category.get(cat, 0) + t['amount']
    
    if expense_by_category:
        print("\n🔥 TOP 3 DANH MỤC CHI NHIỀU NHẤT:")
        top3 = sorted(expense_by_category.items(), key=lambda x: x[1], reverse=True)[:3]
        for i, (cat, amount) in enumerate(top3, 1):
            percentage = (amount / total_expense) * 100 if total_expense > 0 else 0
            print(f"   {i}. {cat:.<30} {amount:>12,.0f} VNĐ ({percentage:.1f}%)")
    
    # Biểu đồ đơn giản
    print("\n📈 BIỂU ĐỒ CHI TIÊU:")
    if expense_by_category:
        max_amount = max(expense_by_category.values())
        for cat, amount in sorted(expense_by_category.items(), key=lambda x: x[1], reverse=True):
            bar_length = int((amount / max_amount) * 40)
            bar = "█" * bar_length
            print(f"   {cat:.<15} {bar} {amount:,.0f}")

# ===== CHỨC NĂNG 4: THỐNG KÊ THEO DANH MỤC =====
def statistics_by_category(transactions, categories):
    """Thống kê chi tiết theo danh mục"""
    if not transactions:
        print("\n⚠️  Chưa có dữ liệu để thống kê!")
        return
    
    print("\n" + "="*55)
    print("               THỐNG KÊ THEO DANH MỤC")
    print("="*55)
    
    # Thống kê chi
    print("\n💸 CHI TIÊU:")
    print("-"*55)
    chi_by_cat = {}
    for t in transactions:
        if t['type'] == 'chi':
            cat = t['category']
            chi_by_cat[cat] = chi_by_cat.get(cat, 0) + t['amount']
    
    total_chi = sum(chi_by_cat.values())
    if chi_by_cat:
        for cat in categories['chi']:
            amount = chi_by_cat.get(cat, 0)
            percentage = (amount / total_chi) * 100 if total_chi > 0 else 0
            print(f"  {cat:.<20} {amount:>15,.0f} VNĐ ({percentage:>5.1f}%)")
        print("-"*55)
        print(f"  {'TỔNG CỘNG':.<20} {total_chi:>15,.0f} VNĐ")
    else:
        print("  Chưa có giao dịch chi nào")
    
    # Thống kê thu
    print("\n💰 THU NHẬP:")
    print("-"*55)
    thu_by_cat = {}
    for t in transactions:
        if t['type'] == 'thu':
            cat = t['category']
            thu_by_cat[cat] = thu_by_cat.get(cat, 0) + t['amount']
    
    total_thu = sum(thu_by_cat.values())
    if thu_by_cat:
        for cat in categories['thu']:
            amount = thu_by_cat.get(cat, 0)
            percentage = (amount / total_thu) * 100 if total_thu > 0 else 0
            print(f"  {cat:.<20} {amount:>15,.0f} VNĐ ({percentage:>5.1f}%)")
        print("-"*55)
        print(f"  {'TỔNG CỘNG':.<20} {total_thu:>15,.0f} VNĐ")
    else:
        print("  Chưa có giao dịch thu nào")

# ===== CHỨC NĂNG 5: KIỂM TRA SỐ DƯ =====
def check_balance(transactions):
    """Kiểm tra số dư hiện tại"""
    total_income = sum(t['amount'] for t in transactions if t['type'] == 'thu')
    total_expense = sum(t['amount'] for t in transactions if t['type'] == 'chi')
    balance = total_income - total_expense
    
    print("\n" + "="*60)
    print("                     KIỂM TRA SỐ DƯ")
    print("="*60)
    print(f"💰 Tổng thu:                 {total_income:>20,.0f} VNĐ")
    print(f"💸 Tổng chi:                 {total_expense:>20,.0f} VNĐ")
    print("-"*60)
    
    if balance >= 0:
        print(f"✅ Số dư:                    {balance:>20,.0f} VNĐ")
        if balance > 0:
            print(f"\n💡 Bạn còn dư {balance:,.0f} VNĐ. Hãy quản lý tốt số tiền này!")
        else:
            print("\n⚠️  Số dư bằng 0. Hãy cẩn thận với các khoản chi tiêu tiếp theo!")
    else:
        print(f"❌ Số dư:          {balance:>20,.0f} VNĐ")
        print(f"\n⚠️  BẠN ĐANG CHI VƯỢT MỨC {abs(balance):,.0f} VNĐ!")
        print("    Hãy xem xét giảm chi tiêu hoặc tăng thu nhập.")
    print("="*60)

# ===== CHỨC NĂNG 6: SỬA GIAO DỊCH =====
def edit_transaction(transactions, categories):
    """Sửa thông tin giao dịch"""
    if not transactions:
        print("\n⚠️  Chưa có giao dịch nào để sửa!")
        return
    
    print("\n" + "="*60)
    print("                     SỬA GIAO DỊCH")
    print("="*60)
    
    # Hiển thị danh sách giao dịch gần nhất
    print("\nGiao dịch gần nhất:")
    for t in sorted(transactions, key=lambda x: x['id'], reverse=True)[:10]:
        print(f"  ID {t['id']}: {t['date']} - {t['type']} - {t['amount']:,.0f} - {t['category']}")
    
    try:
        trans_id = int(input("\nNhập ID giao dịch cần sửa: "))
        transaction = next((t for t in transactions if t['id'] == trans_id), None)
        
        if not transaction:
            print(f"❌ Không tìm thấy giao dịch với ID {trans_id}!")
            return
        
        print(f"\nThông tin hiện tại:")
        print(f"  Ngày: {transaction['date']}")
        print(f"  Loại: {transaction['type']}")
        print(f"  Số tiền: {transaction['amount']:,.0f} VNĐ")
        print(f"  Danh mục: {transaction['category']}")
        print(f"  Mô tả: {transaction['description']}")
        
        # Sửa từng trường
        date = input(f"\nNgày mới (Enter = giữ nguyên '{transaction['date']}'): ").strip()
        if date and validate_date(date):
            transaction['date'] = date
        
        trans_type = input(f"Loại mới (Enter = giữ nguyên '{transaction['type']}'): ").strip().lower()
        if trans_type and validate_type(trans_type):
            transaction['type'] = trans_type
            
            # Nếu đổi loại, cần chọn lại danh mục
            print(f"\nDanh mục {trans_type}:")
            cats = categories[trans_type]
            for i, cat in enumerate(cats, 1):
                print(f"  {i}. {cat}")
            
            cat_choice = input(f"Chọn danh mục mới (1-{len(cats)}, Enter = giữ nguyên): ").strip()
            if cat_choice:
                try:
                    cat_idx = int(cat_choice) - 1
                    if 0 <= cat_idx < len(cats):
                        transaction['category'] = cats[cat_idx]
                except ValueError:
                    pass
        
        amount = input(f"Số tiền mới (Enter = giữ nguyên '{transaction['amount']:,.0f}'): ").strip()
        if amount and validate_amount(amount):
            transaction['amount'] = float(amount)
        
        description = input(f"Mô tả mới (Enter = giữ nguyên): ").strip()
        if description:
            transaction['description'] = description
        
        save_transactions(transactions)
        print(f"\n✅ Đã cập nhật giao dịch #{trans_id} thành công!")
        
    except ValueError:
        print("❌ ID không hợp lệ!")

# ===== CHỨC NĂNG 7: XÓA GIAO DỊCH =====
def delete_transaction(transactions):
    """Xóa giao dịch"""
    if not transactions:
        print("\n⚠️  Chưa có giao dịch nào để xóa!")
        return
    
    print("\n" + "="*60)
    print("                     XÓA GIAO DỊCH")
    print("="*60)
    
    # Hiển thị danh sách giao dịch gần nhất
    print("\nGiao dịch gần nhất:")
    for t in sorted(transactions, key=lambda x: x['id'], reverse=True)[:10]:
        print(f"  ID {t['id']}: {t['date']} - {t['type']} - {t['amount']:,.0f} - {t['category']}")
    
    try:
        trans_id = int(input("\nNhập ID giao dịch cần xóa: "))
        transaction = next((t for t in transactions if t['id'] == trans_id), None)
        
        if not transaction:
            print(f"❌ Không tìm thấy giao dịch với ID {trans_id}!")
            return
        
        print(f"\nThông tin giao dịch:")
        print(f"  Ngày: {transaction['date']}")
        print(f"  Loại: {transaction['type']}")
        print(f"  Số tiền: {transaction['amount']:,.0f} VNĐ")
        print(f"  Danh mục: {transaction['category']}")
        print(f"  Mô tả: {transaction['description']}")
        
        confirm = input("\n⚠️  Bạn có chắc chắn muốn xóa? (yes/no): ").strip().lower()
        if confirm == 'yes':
            transactions.remove(transaction)
            save_transactions(transactions)
            print(f"\n✅ Đã xóa giao dịch #{trans_id} thành công!")
        else:
            print("\n❌ Đã hủy thao tác xóa.")
            
    except ValueError:
        print("❌ ID không hợp lệ!")

# ===== CHỨC NĂNG 8: TÌM KIẾM =====
def search_transactions(transactions):
    """Tìm kiếm giao dịch"""
    if not transactions:
        print("\n⚠️  Chưa có giao dịch nào để tìm kiếm!")
        return
    
    print("\n" + "="*60)
    print("                     TÌM KIẾM GIAO DỊCH")
    print("="*60)
    print("1. Tìm theo ngày")
    print("2. Tìm theo danh mục")
    print("3. Tìm theo khoảng số tiền")
    print("4. Tìm theo loại (thu/chi)")
    
    choice = input("\nChọn cách tìm kiếm (1-4): ").strip()
    
    results = []
    
    if choice == '1':
        date = input("Nhập ngày cần tìm (dd-mm-yyyy): ").strip()
        results = [t for t in transactions if t['date'] == date]
        
    elif choice == '2':
        category = input("Nhập danh mục cần tìm: ").strip()
        results = [t for t in transactions if category.lower() in t['category'].lower()]
        
    elif choice == '3':
        try:
            min_amount = float(input("Số tiền tối thiểu: "))
            max_amount = float(input("Số tiền tối đa: "))
            results = [t for t in transactions if min_amount <= t['amount'] <= max_amount]
        except ValueError:
            print("❌ Số tiền không hợp lệ!")
            return
            
    elif choice == '4':
        trans_type = input("Loại giao dịch (chi/thu): ").strip().lower()
        if trans_type in ['chi', 'thu']:
            results = [t for t in transactions if t['type'] == trans_type]
    
    # Hiển thị kết quả
    if results:
        print(f"\n✅ Tìm thấy {len(results)} giao dịch:")
        print("-"*90)
        print(f"{'ID':<5} {'Ngày':<13} {'Loại':<6} {'Số tiền':>15} {'Danh mục':<15} {'Mô tả'}")
        print("-"*90)
        for t in results:
            print(f"{t['id']:<5} {t['date']:<13} {t['type']:<6} "
                  f"{t['amount']:>15,.0f} {t['category']:<15} {t['description'][:20]}")
        print("-"*90)
    else:
        print("\n❌ Không tìm thấy giao dịch nào phù hợp!")

# ===== CHỨC NĂNG 9: XUẤT BÁO CÁO =====
def generate_monthly_report(transactions):
    """Xuất báo cáo theo tháng"""
    if not transactions:
        print("\n⚠️  Chưa có dữ liệu để xuất báo cáo!")
        return
    
    print("\n" + "="*60)
    print("                     XUẤT BÁO CÁO THÁNG")
    print("="*60)
    
    month_year = input("Nhập tháng/năm (mm-yyyy): ").strip()
    
    try:
        # Lọc giao dịch theo tháng
        month_transactions = [t for t in transactions if t['date'].endswith(month_year)]
        
        if not month_transactions:
            print(f"\n❌ Không có giao dịch nào trong tháng {month_year}!")
            return
        
        # Tính toán
        total_income = sum(t['amount'] for t in month_transactions if t['type'] == 'thu')
        total_expense = sum(t['amount'] for t in month_transactions if t['type'] == 'chi')
        balance = total_income - total_expense
        
        # Tạo nội dung báo cáo
        report = []
        report.append("="*70)
        report.append(f"                 BÁO CÁO CHI TIÊU THÁNG {month_year.upper()}")
        report.append("="*70)
        report.append(f"\nNgày xuất báo cáo: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
        report.append(f"\n📊 TỔNG QUAN:")
        report.append(f"   Tổng thu:           {total_income:>20,.0f} VNĐ")
        report.append(f"   Tổng chi:           {total_expense:>20,.0f} VNĐ")
        report.append(f"   Số dư:              {balance:>20,.0f} VNĐ")
        report.append(f"   Tổng giao dịch:     {len(month_transactions):>20} giao dịch")
        
        # Chi tiết giao dịch
        report.append(f"\n📋 CHI TIẾT GIAO DỊCH:")
        report.append("-"*80)
        report.append(f"{'Ngày':<13} | {'Loại':<6} | {'Số tiền':>15} | {'Danh mục':<15} | {'Mô tả'}")
        report.append("-"*80)
        
        for t in sorted(month_transactions, key=lambda x: x['date']):
            report.append(f"{t['date']:<13} | {t['type']:<6} | "
                         f"{t['amount']:>15,.0f} | {t['category']:<15} | {t['description']}")
        
        report.append("="*80)
        
        # Lưu vào file
        filename = f"monthly_report_{month_year}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write('\n'.join(report))
        
        print(f"\n✅ Đã xuất báo cáo vào file: {filename}")
        print("\nNội dung báo cáo:")
        print('\n'.join(report))
        
    except Exception as e:
        print(f"\n❌ Lỗi khi xuất báo cáo: {e}")

# ===== CHƯƠNG TRÌNH CHÍNH =====
def main():
    """Hàm chính của chương trình"""
    print("\n" + "🎉"*30)
    print("     CHÀO MỪNG ĐÊN VỚI HỆ THỐNG QUẢN LÝ CHI TIÊU")
    print("🎉"*30)
    
    # Load dữ liệu
    transactions = load_transactions()
    categories = load_categories()
    
    print(f"\n✅ Đã tải {len(transactions)} giao dịch từ hệ thống")
    
    # Vòng lặp chính
    while True:
        try:
            display_menu()
            choice = input("\nChọn chức năng (0-9): ").strip()
            
            if choice == '1':
                add_transaction(transactions, categories)
                
            elif choice == '2':
                view_transactions(transactions)
                
            elif choice == '3':
                view_statistics(transactions)
                
            elif choice == '4':
                statistics_by_category(transactions, categories)
                
            elif choice == '5':
                check_balance(transactions)
                
            elif choice == '6':
                edit_transaction(transactions, categories)
                
            elif choice == '7':
                delete_transaction(transactions)
                
            elif choice == '8':
                search_transactions(transactions)
                
            elif choice == '9':
                generate_monthly_report(transactions)
                
            elif choice == '0':
                print("\n" + "="*60)
                print("     CẢM ƠN BẠN ĐÃ SỬ DỤNG HỆ THỐNG!")
                print("     Chúc bạn quản lý tài chính hiệu quả! 💰")
                print("="*60)
                break
                
            else:
                print("\n❌ Lựa chọn không hợp lệ! Vui lòng chọn từ 0-9.")
            
            # Đợi người dùng nhấn Enter để tiếp tục
            input("\n📌 Nhấn Enter để tiếp tục...")
            
        except KeyboardInterrupt:
            print("\n\n⚠️  Chương trình bị gián đoạn!")
            print("Đang lưu dữ liệu...")
            save_transactions(transactions)
            print("✅ Đã lưu dữ liệu. Tạm biệt!")
            break
            
        except Exception as e:
            print(f"\n❌ Đã xảy ra lỗi: {e}")
            print("Vui lòng thử lại!")

# Chạy chương trình
if __name__ == "__main__":
    main()