import mysql.connector
from werkzeug.security import generate_password_hash
import getpass

print("\n=== EMERGENCY ADMIN PASSWORD RESET ===")

try:
    # 1. Securely ask for the new password in the terminal
    # (getpass hides the characters while you type, just like logging into a server)
    new_password = getpass.getpass("Enter a new admin password: ")
    confirm_password = getpass.getpass("Confirm new password: ")

    if new_password != confirm_password:
        print("\n[!] ERROR: Passwords do not match. Please run the script again.")
    elif len(new_password) < 1:
        print("\n[!] ERROR: Password cannot be empty.")
    else:
        print("\nConnecting to database...")
        # 2. Connect to your database
        conn = mysql.connector.connect(
            host="localhost", 
            user="root", 
            password="", 
            database="maaganga_db"
        )
        cursor = conn.cursor()

        # 3. Hash the new password and update the database
        hashed_pw = generate_password_hash(new_password)
        cursor.execute("UPDATE tbladmin SET password = %s WHERE username = 'admin'", (hashed_pw,))
        conn.commit()

        print("\n[SUCCESS] Admin password has been securely updated!")
        print("You can now go to your website and log in.")

except mysql.connector.Error as err:
    print(f"\n[!] Database Error: {err}")
except Exception as e:
    print(f"\n[!] An error occurred: {e}")
finally:
    if 'cursor' in locals(): cursor.close()
    if 'conn' in locals(): conn.close()