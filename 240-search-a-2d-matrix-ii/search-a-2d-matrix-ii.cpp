class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        int n=matrix[0].size();
        int m=matrix.size();
        for(auto i=0;i<m;i++){
            int low=0,high=n-1;
            if (matrix[i][0]==target) {
                return true;}
            while(low<=high){
                int mid = low+(high-low)/2;
                if (matrix[i][mid]==target){
                    return true;
                }
                else if (matrix[i][mid]<target){
                    low=mid+1;
                }
                else{
                    high=mid-1;
                }
            }

        } 
        return false;
    }
};