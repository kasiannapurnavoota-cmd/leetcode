class Solution {
public:
    int maxFrequencyElements(vector<int>& nums) {
        int max_fre=0,res=0;
        map<int,int>fre;
        for (int i:nums){
            fre[i]++;
            if (fre[i]>max_fre) max_fre=fre[i];
        }
        for(auto it=fre.begin(); it!=fre.end() ; ++it){
            if (it->second ==  max_fre) res+=max_fre;
        }
        return res;

    }
};