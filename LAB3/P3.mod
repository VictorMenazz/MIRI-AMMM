/*********************************************
 * OPL 22.1.1.0 Model
 * Author: victo
 * Creation Date: 21 oct. 2024 at 10:24:16
 *********************************************/
int nTasks =...;
int nCPUs =...;
int nThreads =...;
int nCores =...;

range T = 1 .. nTasks ;
range C = 1 .. nCPUs ;
range H = 1 .. nThreads;
range K = 1 .. nCores;

float rh [ h in H ]=...;
float rc [ c in C ]=...;

int CK [c in C , k in K]=...;
int TH [t in T , h in H]=...;

int H_t [ t in T ];
int K_c [ c in C ];

dvar boolean x_tc [ t in T , c in C ];
dvar boolean x_hk [ h in H , k in K ];
dvar boolean c_unused [ c in C ];
dvar float+ z;

execute {
  	for (var t = 1; t <= nTasks; ++t) {
  		H_t[t] = 0;
  		for (var h = 1; h <= nThreads; ++h) {
  			if (TH[t][h]) H_t[t]++;
  		}  		
  	}  		
  			
  	for (var c = 1; c <= nCPUs; ++c) {
  		K_c[c] = 0;
  		for (var k = 1; k <= nCores; ++k) {
  			if (CK[c][k]) K_c[c]++;
  		}  		
    }   
};

// Objective
maximize sum ( c in C ) c_unused [ c ];

subject to {
	// Constraint 1
	forall ( h in H )
		sum ( k in K ) x_hk [ h , k ] == 1;

	// Constraint 2
	forall ( t in T )
	  forall ( c in C )
	    sum ( h in H ) sum ( k in K ) TH[ t , h ] * CK [ c , k] * x_hk [ h , k ] == H_t [ t ] * x_tc [ t , c ];
	
	// Constraint 3
	forall ( c in C )
	  forall ( k in K )
		sum ( h in H ) (rh [ h ] * x_hk [ h , k ] * CK [ c , k ]) <= rc [ c ];
	
	// Constraint 4
	//forall ( c in C )
	  //(1/(K_c [ c ] * rc [ c ])) * (sum ( h in H ) (sum ( k in K ) rh [ h ] * x_hk [ h , k ] * CK [ c , k ])) <= z;	
	  
	// Constraint 5
	forall ( c in C )
	  sum ( t in T ) x_tc[ t , c ] <= (nTasks*(1 - c_unused [ c ]));
	  
}