#include <stdlib.h>
#include <errno.h>
#include <stdio.h>
#include <string.h>
#include <math.h>

#include "dequef.h"

/*
   Refactor operations.
   Increase or decrease the size of the array.
   i --> Increase according to the policy
   d --> Decrease according to the policy
   m --> Decrease to D.mincap
*/
int refactor(dequef* D, char operation) {
   long escala;
   if (operation == 'i') {escala = D -> cap * D -> factor;}
   else if (operation == 'd') {escala = D -> cap / D -> factor;}
   else if (operation == 'm') {escala = D -> mincap;}
   else{return 0;}
   
   float* auxiliar = malloc(escala * sizeof(float));
   if (auxiliar == NULL) {
      return 0;
   }
   else {
      for (int i = 0; i < D -> size; i ++) {
         auxiliar[i] = D -> data[(D -> first + i) % D -> cap];
      }
      free(D -> data);
      D -> data = auxiliar;
      D -> cap = escala;
      D -> first = 0;
      return 1;
   }
}


/**
   Create an empty deque of floats.

   capacity is both the initial and minimum capacity.
   factor is the resizing factor, larger than 1.0.

   On success it returns the address of a new dequef.
   On failure it returns NULL.
**/
dequef* df_alloc(long capacity, double factor) {
   dequef* D = malloc(sizeof(dequef));
   D -> data = malloc(capacity * sizeof(float));
   D -> first = 0;
   D -> size = 0;
   D -> cap = capacity;
   D -> mincap = capacity;
   D -> factor = factor;
   return D;
}


/**
  Release a dequef and its data.
  It is known that the dequef != NULL
**/
void df_free(dequef* D) {
   free(D -> data);
   free(D);
}


/**
   The size of the deque.
**/
long df_size(dequef* D) {
   return D -> size;
}


/**
   Add x to the end of D.

   If the array is full, it first tries to increase the array size to
   capacity*factor.

   On success it returns 1.
   If attempting to resize the array fails then it returns 0 and D remains unchanged.
**/
int df_push(dequef* D, float x) {
   if (D -> size == 0) {
      D -> data[D -> first] = x;
      D -> size ++;
      return 1;
   }
   else if (D -> size == D -> cap) {
      if (refactor(D, 'i') == 0) {
         return 0;
      }
   }
   D -> data[(D -> first + D -> size) % D -> cap] = x;
   D -> size ++;
   return 1;
}


/**
   Remove a float from the end of D and return it.

   If the deque has capacity/(factor^2) it tries to reduce the array size to
   capacity/factor.  If capacity/factor is smaller than the minimum capacity,
   the minimum capacity is used instead.  If it is not possible to resize, then
   the array size remains unchanged.

   It returns the float removed from D.
   What happens if D is empty before the call? --> Nothing
**/
float df_pop(dequef* D) {
   float x = D -> data[(D -> first + D -> size - 1) % D -> cap];
   D -> size --;
   if (D -> size == (D -> cap / pow(D -> factor, 2))) {
      if ((D -> cap / D -> factor) < D -> mincap) {refactor(D, 'm');}
      else {refactor(D, 'd');}
   }
   return x;
}


/**
   Add x to the beginning of D.

   If the array is full, it first tries to increase the array size to
   capacity*factor.

   On success it returns 1.
   If attempting to resize the array fails then it returns 0 and D remains unchanged.
**/
int df_inject(dequef* D, float x) {
   if (D -> size == 0) {
      D -> data[D -> first] = x;
      D -> size ++;
      return 1;
   }
   else if (D -> size == D -> cap) {
      if (refactor(D, 'i') == 0) {
         return 0;
      }
   }
   D -> first = (D -> first + D -> cap - 1) % D -> cap;
   D -> data[D -> first] = x;
   D -> size ++;
   return 1;
}


/**
   Remove a float from the beginning of D and return it.

   If the deque has capacity/(factor^2) elements, this function tries to reduce
   the array size to capacity/factor.  If capacity/factor is smaller than the
   minimum capacity, the minimum capacity is used instead.

   If it is not possible to resize, then the array size remains unchanged.

   It returns the float removed from D.
   What happens if D is empty before the call? --> Nothing
**/
float df_eject(dequef* D) {
   float x = D -> data[D -> first];
   D -> first = (D -> first + 1) % D -> cap;
   D -> size --;
   if (D -> size == D -> cap / pow(D -> factor, 2)) {
      if (D -> cap / D -> factor < D -> mincap) {refactor(D, 'm');}
      else {refactor(D, 'd');}
   }
   return x;
}


/**
   Set D[i] to x.

   If i is not in [0,|D|-1]] what happens then? --> Nothing
**/
void df_set(dequef* D, long i, float x) {
   D -> data[(D -> first + i) % D -> cap] = x;
}


/**
   Return D[i].

   If i is not in [0,|D|-1]] what happens then? --> Nothing
**/
float df_get(dequef* D, long i) {
   return D -> data[(D -> first + D -> cap + i) % D -> cap];
}


/**
   Print the elements of D in a single line.
**/
void df_print(dequef* D) {
   printf("deque (%ld):", D -> size);
   for (int i = 0; i < D -> size; i++) {
      printf(" %.1f", D -> data[(D -> first + D -> cap + i) % D -> cap]);
   }
   printf(" \n");
}