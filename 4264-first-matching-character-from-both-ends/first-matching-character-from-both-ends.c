int firstMatchingIndex(char* s) {
    int l=strlen(s);
    if (l%2==0){
    for (int i=0;i<l/2;i++){
        if(s[i]==s[l-i-1]) return i;
    }
    return -1;
    }
    else{
        for(int i=0;i<l/2;i++){
            if (s[i]==s[l-i-1]) return i;
        }
        return l/2;
    }
}