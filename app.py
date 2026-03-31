import pickle
import warnings

# Sklearn version warnings edhavadhu vandha adhai hide panna
warnings.filterwarnings("ignore")

# 1. Namma train panna pudhu Model and Vectorizer-a load pandrom
print("Loading Intelligent AI Model... Please wait 🧠")
try:
    model = pickle.load(open('sms_model.pkl', 'rb'))
    vectorizer = pickle.load(open('vectorizer.pkl', 'rb'))
    print("✅ AI Brain Loaded Successfully!\n")
except FileNotFoundError:
    print("❌ Error: 'sms_model.pkl' or 'vectorizer.pkl' file kidaikala. Folder-a check pannunga!")
    exit()

print("="*50)
print("   🚀 INTELLIGENT SMS CLASSIFIER (REVIEW 1)   ")
print("="*50)
print("(Type 'exit' to stop the program)\n")

# Transactional messages-a kandupidikka thevayana keywords (Added hdfc, sbi)
txn_keywords = ['otp', 'bank', 'debited', 'credited', 'acct', 'account', 'rs.', 'inr', 'balance', 'txn', 'alert', 'amount', 'hdfc', 'sbi', 'icici']

# 2. Continuous-a input vanga oru loop
while True:
    user_input = input("📩 Enter your SMS message: ")

    if user_input.lower() == 'exit':
        print("\n👋 Exiting... All the best for your Mini Project Review!")
        break

    if user_input.strip() == "":
        print("⚠️ Please enter a valid message.\n")
        continue

    text_lower = user_input.lower()
    
    # 🔥 STEP 1: PRIORITY CHECK - Rule-Based Transactional Override
    is_transactional = any(keyword in text_lower for keyword in txn_keywords)
    
    print("-" * 50)
    
    if is_transactional:
        print("🏦 RESULT : TRANSACTIONAL ALERT / OTP")
        print("🔔 ACTION : Safe - Important Alert")
        
    # 🔥 STEP 2: ML MODEL CHECK - Only if it's not a bank message
    else:
        # Text-a numbers-a maathi ML prediction pandrathu
        vectorized_msg = vectorizer.transform([user_input])
        prediction = model.predict(vectorized_msg)

        if prediction[0] == 'spam':
            print("🚨 RESULT : SPAM / PROMOTIONAL MESSAGE")
            print("🛡️ ACTION : Moved to Spam Folder")
        else:
            print("💬 RESULT : PERSONAL / NORMAL MESSAGE")
            print("✅ ACTION : Safe - Inbox")
            
    print("-" * 50 + "\n")