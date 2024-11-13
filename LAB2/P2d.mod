/*********************************************
 * OPL 22.1.1.0 Model
 * Author: victo
 * Creation Date: 21 oct. 2024 at 10:24:16
 *********************************************/
int nTasks =...;
int nCPUs =...;
int K = ...;

range T = 1 .. nTasks ;
range C = 1 .. nCPUs ;

float rt [ t in T ]=...;
float rc [ c in C ]=...;

dvar boolean x_tc [ t in T , c in C ];
dvar float+ z ;

execute {
  	var total_res_cpus = 0;
  	for (var c = 1; c <= nCPUs; c++)
  		total_res_cpus += rc[c];
  	
  	var total_res_req = 0;
  	for (var t = 1; t <= nTasks; t++)
  		total_res_req += rt[t];
  		
  	writeln("Total available capacity: " + total_res_cpus);
  	writeln("Total resources requested: " + total_res_req);
  	
  	if (total_res_cpus >= total_res_req)
  		writeln("Enough total capacity");
  	else
  		writeln("More resources requested than the expected");
};

// Objective
minimize z ;

subject to {
	// Constraint 1
	forall ( t in T )
		sum ( c in C ) x_tc [ t , c ] <= 1;
		
	// Constraint 2
	sum ( t in T ) sum (c in C) x_tc [ t , c ] >= nTasks - K;
	  	
	// Constraint 3
	forall ( c in C )
		sum ( t in T ) rt [ t ]* x_tc [ t , c ] <= rc [ c ];
	// Constraint 4
	forall ( c in C )
		z >= ( 1 / rc [ c ])* sum ( t in T ) rt [ t ]* x_tc [ t , c ];
}