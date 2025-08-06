function copyReferralCode() {
    const referralCode = document.getElementById('referral-code');
    const textArea = document.createElement('textarea');
    textArea.value = referralCode.innerText;
    document.body.appendChild(textArea);
    textArea.select();
    document.execCommand('copy');
    document.body.removeChild(textArea);
    alert('Referral code copied: ' + referralCode.innerText);
}
