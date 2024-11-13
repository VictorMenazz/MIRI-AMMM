/*********************************************
 * OPL 22.1.1.0 Model
 * Author: victo
 * Creation Date: Sep 30, 2024 at 1:29:10 PM
 *********************************************/
main {
	var src = new IloOplModelSource ( "P1.mod" );
	var def = new IloOplModelDefinition ( src );
	
	var cplex = new IloCplex ();
	var model = new IloOplModel ( def , cplex );
	
	var data = new IloOplDataSource ( "P1.dat" );
	
	model . addDataSource ( data );
	model . generate ();
	
	cplex . epgap = 0.01 ;
	
	if ( cplex . solve ()) {
		writeln ( "Max load " + cplex . getObjValue () + "%" );
		for ( var c = 1 ; c <= model . nCPUs ; c ++) {
			var load = 0 ;
			for ( var t = 1 ; t <= model . nTasks ; t ++)
				load +=( model . rt [ t ]* model . x_tc [ t ][ c ]);
				load = ( 1 / model . rc [ c ])* load ;
				writeln ( "CPU " + c + " loaded at " + load + "%" );
			}
		}
	else {
		writeln ( "Not solution found" );
	}
	model . end ();
	data . end ();
	def . end ();
	cplex . end ();
	src . end ();
};