/*********************************************
 * OPL 22.1.1.0 Model
 * Author: victo
 * Creation Date: 19 nov. 2024 at 22:34:06
 *********************************************/
// Problem parameters
int D = ...;
int N = ...;

range I = 1 .. N;
range P = 1 .. D;

int n[p in P] = ...;
int d[i in I] = ...;

float m[i in I][j in I] = ...;

// Decision variables
dvar boolean x[i in I];         // x[i] = 1 if faculty member i is selected, 0 otherwise
dvar boolean y[i in I][j in I]; // y[i][j] = 1 if both i and j are in the committee, 0 otherwise

// Objective function
maximize (sum(i in I, j in I: j > i) m[i][j] * y[i][j]) / ((sum(p in P) n[p] * ((sum(p in P) n[p])-1))/2);

// Constraints
subject to {
    // Committee size constraint
    sum(i in I) x[i] == sum(p in P) n[p];
    
    // Department representation constraint
    forall(p in P) {
        sum(i in I : d[i] == p) x[i] == n[p];
    }
    
    // Consistency between x[i] and y[i][j]
    forall(i in I, j in I : i != j) {
        y[i][j] <= x[i];
        y[i][j] <= x[j];
        y[i][j] >= x[i] + x[j] - 1;
    }
    
    // Incompatible pairs cannot both be in the committee
    forall(i in I, j in I : m[i][j] == 0) {
        y[i][j] == 0;
    }
    
    // Low compatibility pairs must have a mediator
    forall(i in I, j in I : i < j && 0 < m[i][j] && m[i][j] < 0.15) {
        sum(k in I : m[i][k] > 0.85 && m[k][j] > 0.85) x[k] >= x[i] + x[j] - 1;
    }
}

execute {
  	// Optional execute block for initialization or debugging
  	writeln("Model initialized successfully!");
  	writeln("------ Intern computations ------");
  	
  	var total_compatibility = 0;
  	for (var i = 1; i <= N; ++i) {
  	  for (var j = i + 1; j <= N; ++j) {
  	    total_compatibility += m[i][j] * y[i][j];
  	  }
  	}
  	
  	writeln("Total Compatibility = "+ total_compatibility);
  	
  	var commission_members = 0;
  	for(var p = 1; p <= D; ++p) {
  	  commission_members += n[p];
  	}
  	
  	writeln("Commission Members = "+ commission_members);
  	
  	var num_pairs = ((commission_members * (commission_members - 1)) / 2);
  	
  	writeln("Number of Pairs: "+ num_pairs);
  	
  	writeln("---------------------------------");
  	writeln();
  	writeln("------------ RESULTS ------------");
  	
  	var objective = (total_compatibility/num_pairs);
  	
    // Retrieve and print the objective value
    writeln("OBJECTIVE: "+ objective);
    
    // Retrieve and print the selected committee members
    writeln("Commission: ");
    for (var i = 1; i <= N; ++i) {
        if (x[i] == 1) {
            write(i, " ");
        }
    }
    writeln();
    writeln("---------------------------------");
    writeln();
}
 