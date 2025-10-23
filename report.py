from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import datetime
import os

def create_deletion_report(file_path, deletion_method="shred (3-pass overwrite)"):
    """
    Generates a PDF report for the secure file deletion.
    
    Args:
        file_path (str): The name of the file/folder that was deleted.
        deletion_method (str): The method used for deletion.
    """
    # Create the 'reports' directory if it doesn't exist
    report_dir = "reports"
    os.makedirs(report_dir, exist_ok=True)
    
    # Generate a unique filename for the report
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    report_filename = os.path.join(report_dir, f"deletion_report_{timestamp}.pdf")
    
    c = canvas.Canvas(report_filename, pagesize=letter)
    
    # Set up the content for the report
    width, height = letter
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Secure File Deletion Report")
    
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 80, f"Timestamp: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    c.drawString(50, height - 100, f"Deleted Item: {file_path}")
    c.drawString(50, height - 120, f"Deletion Method: {deletion_method}")
    
    c.save()
    print(f"Deletion report created: {report_filename}")