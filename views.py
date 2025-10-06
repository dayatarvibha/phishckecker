from django.shortcuts import render

# Create your views here.
def home(request):
    if request.method=='POST':
        
        import re
# ********************************************************************
        # Simple phishing indicators
        PHISHING_KEYWORDS = [
            "login", "verify", "update", "secure", "account", 
            "banking", "paypal", "free", "bonus", "click", "password"
        ]

        def check_phishing(url):
            # Rule 1: suspicious if contains certain keywords
            for keyword in PHISHING_KEYWORDS:
                if keyword in url.lower():
                    return "⚠️ This link looks like a Phishing attack ❌"

            # Rule 2: if URL uses IP address instead of domain
            if re.match(r"^https?://\d+\.\d+\.\d+\.\d+", url):
                return "⚠️ Suspicious: Link uses IP address instead of domain"

            return "✅ This link looks Safe"
# **************************************************************        
        url1 = request.POST.get('url')
        result = check_phishing(url1)
        return render(request,'index.html',{'data':result})
    return render(request,'index.html')