C This file contains a Fortran subprogram to calculate the dot product of two vectors.

      SUBROUTINE DOT_PRODUCT_VEC(N, A, B, RESULT)
C     This subroutine calculates the dot product of two vectors A and B.
C     N: Integer, the number of elements in the vectors.
C     A, B: Real arrays of size N, the input vectors.
C     RESULT: Real, the output dot product.

      INTEGER N
      REAL A(N), B(N), RESULT
      INTEGER I

      RESULT = 0.0
      DO 10 I = 1, N
          RESULT = RESULT + A(I) * B(I)
   10 CONTINUE

      RETURN
      END