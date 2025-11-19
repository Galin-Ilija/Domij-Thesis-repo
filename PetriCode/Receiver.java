
package Receiver;

import java.io.*;
import java.net.*;
import java.util.*; 
public class Receiver {
public boolean Idle = true;
public boolean Ready ;
Object Sender;
	public Object Init(Object rport) throws Exception {
if(!Idle) throw new RuntimeException("unfulfilled precondition: Idle");
Idle = false;
	/*vars: [__TOKEN__:, sock:]*/

Object __TOKEN__ = null;

Object sock = null;


	sock = new ServerSocket((Integer)rport).accept();

this.Sender = sock;
/*setLCV Transition (id: ID1427031860, name: Init\n<<service(rhost, rport)>>\n<<OpenServerChannel(rport,sock)>>\n<<SetField(Sender, sock)>>\n<<return()>>)*/


Ready = true;

return __TOKEN__;

	
	

}
public Object ReceiverClose() throws Exception {
if(!Ready) throw new RuntimeException("unfulfilled precondition: Ready");
Ready = false;
	/*vars: [__TOKEN__:]*/

Object __TOKEN__ = null;


	
/*setLCV Transition (id: ID1427035248, name: Close \n<<service()>>\n<<return()>>)*/


Idle = true;

return __TOKEN__;

	
	

}
public Object ReceiverReceive() throws Exception {
if(!Ready) throw new RuntimeException("unfulfilled precondition: Ready");
Ready = false;
	/*vars: [__TOKEN__:, mss:, __LOOP_VAR__:Boolean]*/

Object __TOKEN__ = null;

Object mss = null;

Boolean __LOOP_VAR__ = null;


	
{
mss = new ArrayList();
}


__LOOP_VAR__ = true;
do{
	/*vars: [p:]*/

Object p = null;



	
p = new ObjectInputStream(((Socket)Sender).getInputStream()).readObject();

//((List)p).set(0, Integer.parseInt((String) ((List)p).get(0)));

/*System.out.println("Recieved: "+ p.toString());
System.out.println("Recieved_0: "+ ((List)p).get(0).toString());

System.out.println("Recieved eq 0: "+ (((List)p).get(0) == 0));
*/
((List)mss).add(p);

 

  __TOKEN__ = p; /* 'p[0]' */
   



	
  __LOOP_VAR__ = Integer.valueOf(0).equals(((List)__TOKEN__).get(0))
; 
}while(__LOOP_VAR__);
StringBuffer sb = new StringBuffer();
for(int i = 0; i < ((List)mss).size(); i++){
	sb.append( ((List) ((List)mss).get(i)).get(1) );
	
}
__TOKEN__ = sb.toString();
 
/*setLCV Transition (id: ID1427038848, name: Complete\n<<return(__TOKEN__)>>)*/


Ready = true;

return __TOKEN__;

	
	

}

}
