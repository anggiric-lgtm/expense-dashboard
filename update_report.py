import csv
import datetime

def format_rupiah(angka):
    """Format angka menjadi format Rupiah."""
    if isinstance(angka, (int, float)):
        return f"{angka:,}".replace(",", ".")
    return angka

def generate_report_html():
    """Membaca expenses.csv dan menghasilkan report.html."""
    csv_file_path = 'expenses.csv'
    html_file_path = 'report.html'
    
    daily_expenses = []
    total_today = 0
    today_str = datetime.date.today().strftime('%Y-%m-%d')
    
    try:
        with open(csv_file_path, mode='r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            # Column names from the header of expenses.csv
            # 'Tanggal','Kategori','Jumlah','Deskripsi'
            
            for row in reader:
                # Ensure expected keys are present, handle potential missing ones gracefully
                row_date = row.get('Tanggal', 'N/A')
                row_category = row.get('Kategori', 'N/A')
                row_amount_str = row.get('Jumlah', '0').replace('.', '').replace(',', '') # Clean for parsing
                row_description = row.get('Deskripsi', 'N/A')

                try:
                    amount = int(row_amount_str)
                except ValueError:
                    amount = 0 # Treat non-numeric amounts as 0

                if row_date == today_str:
                    total_today += amount
                    daily_expenses.append({
                        'date': row_date,
                        'category': row_category,
                        'amount': amount,
                        'description': row_description
                    })
                    
    except FileNotFoundError:
        # If expenses.csv doesn't exist, proceed with an empty report
        pass
    except Exception as e:
        print(f"Error reading CSV: {e}") # Log error if any

    # Sort daily expenses by time if time information were available, but for now by description is fine
    # If there was a timestamp, we could sort more accurately. For now, order from CSV is preserved.
    
    # Generate HTML content
    html_content = f"""<!DOCTYPE html>
<html>
<head>
    <title>Laporan Pengeluaran</title>
    <style>
        body {{ font-family: sans-serif; line-height: 1.6; margin: 20px; }}
        h1 {{ color: #333; }}
        table {{ border-collapse: collapse; width: 90%; margin: 20px auto; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }}
        th, td {{ border: 1px solid #ddd; padding: 10px; text-align: left; }}
        th {{ background-color: #f2f2f2; font-weight: bold; }}
        tr:nth-child(even) {{ background-color: #f9f9f9; }}
        .total {{ margin-top: 15px; text-align: right; font-weight: bold; font-size: 1.1em; padding-right: 10%; }}
        .currency {{
            font-family: monospace; /* Gunakan font monospace agar alignment angka lebih baik */
        }}
    </style>
</head>
<body>
    <h1>Laporan Pengeluaran Keuangan</h1>
    <p>Ringkasan per {today_str}</p>
    <table>
        <thead>
            <tr>
                <th>Tanggal</th>
                <th>Kategori</th>
                <th>Jumlah (Rp)</th>
                <th>Deskripsi</th>
            </tr>
        </thead>
        <tbody>
"""
    
    # Add rows for today's expenses
    for exp in daily_expenses:
        html_content += f"""            <tr>
                <td>{exp['date']}</td>
                <td>{exp['category']}</td>
                <td class=\"currency\">{format_rupiah(exp['amount'])}</td>
                <td>{exp['description']}</td>
            </tr>
"""

    html_content += f"""
        </tbody>
    </table>
    <div class=\"total\">
        Total Pengeluaran Hari Ini: Rp <span class=\"currency\">{format_rupiah(total_today)}</span>
    </div>
</body>
</html>
"""

    # Write to report.html
    with open(html_file_path, mode='w', encoding='utf-8') as htmlfile:
        htmlfile.write(html_content)

    print(f"Report generated successfully at {html_file_path}")

# Execute the function
if __name__ == "__main__":
    generate_report_html()
