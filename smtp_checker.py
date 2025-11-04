import smtplib
import socket
from typing import List, Dict
import time

def test_smtp_simple(host: str, port: int, encryption: str, email: str, password: str) -> Dict:
    """Simple SMTP test with detailed error reporting"""
    try:
        # Set short timeouts
        socket.setdefaulttimeout(8)
        
        print(f"   Testing {host}:{port} ({encryption})...")
        
        if encryption == 'ssl':
            server = smtplib.SMTP_SSL(host, port, timeout=8)
        else:
            server = smtplib.SMTP(host, port, timeout=8)
            if encryption == 'starttls':
                server.starttls()
        
        server.login(email, password)
        server.quit()
        
        return {'success': True, 'error': None}
        
    except smtplib.SMTPAuthenticationError:
        return {'success': False, 'error': 'Authentication failed - wrong password'}
    except smtplib.SMTPNotSupportedError:
        return {'success': False, 'error': 'SMTP AUTH not supported'}
    except smtplib.SMTPServerDisconnected:
        return {'success': False, 'error': 'Server disconnected'}
    except socket.timeout:
        return {'success': False, 'error': 'Connection timeout'}
    except ConnectionRefusedError:
        return {'success': False, 'error': 'Connection refused'}
    except OSError as e:
        return {'success': False, 'error': f'Network error: {e}'}
    except Exception as e:
        return {'success': False, 'error': f'Unexpected error: {str(e)}'}

def get_smtp_hosts(domain: str) -> List[str]:
    """Get SMTP hosts for domain"""
    provider_hosts = {
        'gmail.com': ['smtp.gmail.com'],
        'googlemail.com': ['smtp.gmail.com'],
        'yahoo.com': ['smtp.mail.yahoo.com'],
        'ymail.com': ['smtp.mail.yahoo.com'],
        'outlook.com': ['smtp-mail.outlook.com'],
        'hotmail.com': ['smtp-mail.outlook.com'],
        'live.com': ['smtp-mail.outlook.com'],
        'msn.com': ['smtp-mail.outlook.com'],
        'aol.com': ['smtp.aol.com'],
        'icloud.com': ['smtp.mail.me.com'],
        'me.com': ['smtp.mail.me.com'],
        'mac.com': ['smtp.mail.me.com'],
        'web.de': ['smtp.web.de'],
        'arcor.de': ['smtp.arcor.de'],
        'libero.it': ['mail.libero.it'],
        'outlook.de': ['smtp-mail.outlook.com'],
    }
    
    return provider_hosts.get(domain, [f'smtp.{domain}', f'mail.{domain}'])

def check_email_smtp(email: str, password: str) -> Dict:
    """Check SMTP for a single email with detailed logging"""
    if not email or '@' not in email:
        return {'valid': False, 'email': email, 'error': 'Invalid email format'}
    
    domain = email.split('@')[-1]
    print(f"Checking: {email} (domain: {domain})")
    
    hosts = get_smtp_hosts(domain)
    print(f"Hosts to test: {hosts}")
    
    port_configs = [(587, 'starttls'), (465, 'ssl'), (25, 'none')]
    
    for host in hosts:
        for port, encryption in port_configs:
            result = test_smtp_simple(host, port, encryption, email, password)
            
            if result['success']:
                print(f"✅ SUCCESS: {host}:{port} ({encryption})")
                return {
                    'valid': True,
                    'email': email,
                    'password': password,
                    'host': host,
                    'port': port,
                    'encryption': encryption
                }
            else:
                print(f"   ❌ Failed: {result['error']}")
                
    return {'valid': False, 'email': email, 'password': password, 'error': 'All configurations failed'}

def process_emails_simple(emails: List[str], max_emails: int = 2) -> List[Dict]:
    """Process emails with simple approach"""
    results = []
    
    for i, line in enumerate(emails[:max_emails]):
        line = line.strip()
        if not line:
            continue
            
        print(f"\n{'='*50}")
        print(f"Processing {i+1}/{min(len(emails), max_emails)}: {line}")
        print(f"{'='*50}")
            
        if ':' in line:
            try:
                email, password = line.split(':', 1)
                email = email.strip()
                password = password.strip()
                
                if email and password:
                    result = check_email_smtp(email, password)
                    results.append(result)
                    status = "VALID" if result['valid'] else "INVALID"
                    print(f"Result: {status}")
                else:
                    print("❌ Empty email or password")
                    results.append({'valid': False, 'email': email, 'password': password, 'error': 'Empty credentials'})
                    
            except Exception as e:
                print(f"❌ Error processing line: {e}")
                results.append({'valid': False, 'email': line.split(':')[0], 'password': '', 'error': f'Processing error: {e}'})
        else:
            print("❌ No colon found in line")
            results.append({'valid': False, 'email': line, 'password': '', 'error': 'No colon in line'})
        
        time.sleep(1)  # Small delay between emails
    
    print(f"\nProcessing complete. Found {sum(1 for r in results if r.get('valid'))} valid configurations")
    return results