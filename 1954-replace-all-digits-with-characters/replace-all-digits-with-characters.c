char shift(char c,int x){
   int i=c+x;
   return (char)i; 
}
char* replaceDigits(char* s) {
    int n=strlen(s);
    for(int i=0;i<n;i++){
        if(i%2!=0){
            s[i]=shift(s[i-1],s[i]-'0');
        }
    }
    return s;
}