public class runningsum{
    public static void main(string[]args){
        int[] a = {2,3,7,9,0,4,5};
        int[] result = new int[a.length];
        result[0] = a[0];
        for (int i = 1; i< a.length; i++){
            int sum = 0;
            for (int j = 0; j<= i; j++){
                sum = sum + a[j];
            }
            result[i]
        } 
        for (int i : result){
            System.out.print(i + ' ');
        }
    }
}`