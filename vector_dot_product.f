C This file contains a Fortran program and subroutine to calculate the dot product of two vectors.

C The main program demonstrates the usage of the subroutine DOT_PRODUCT_SUB.
      PROGRAM MAIN
          INTEGER N
          PARAMETER (N=3)
          REAL A(N), B(N), RESULT
          INTEGER I

C Initialize example vectors A and B
          DO 10 I = 1, N
              A(I) = I * 1.0
              B(I) = I * 2.0
 10       CONTINUE

C Call the subroutine to calculate the dot product
          CALL DOT_PRODUCT_SUB(A, B, N, RESULT)

C Print the result
          PRINT *, 'Dot product result: ', RESULT

      END

C Subroutine to calculate the dot product of two vectors
      SUBROUTINE DOT_PRODUCT_SUB(VEC1, VEC2, SIZE, DOT_PRODUCT_RESULT)
          INTEGER SIZE
          REAL VEC1(SIZE), VEC2(SIZE), DOT_PRODUCT_RESULT
          INTEGER I

C Initialize the result to zero
          DOT_PRODUCT_RESULT = 0.0

C Calculate the sum of products
          DO 20 I = 1, SIZE
              DOT_PRODUCT_RESULT = DOT_PRODUCT_RESULT + VEC1(I) * VEC2(I)
 20       CONTINUE

      END