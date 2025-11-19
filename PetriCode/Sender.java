
package Sender;

import java.io.*;
import java.net.*;
import java.util.*; 
public class Sender {
public boolean Idle = true;
public boolean Open ;
Object Receiver;
	public Object Open(Object server) throws Exception {
if(!Idle) throw new RuntimeException("unfulfilled precondition: Idle");
Idle = false;
	/*vars: [__TOKEN__:, sock:Socket]*/

Object __TOKEN__ = null;

Socket sock = null;


	sock = new Socket((String) ((Map)server).get("host"), (Integer) ((Map)server).get("port"));

this.Receiver = sock;
/*setLCV Transition (id: ID1426771434, name: Open\n<<service(rhost, rport)>>\n<<OpenChannel()>>\n<<SetField(Receiver, sock)>>\n<<return()>>)*/


Open = true;

return __TOKEN__;

	
	

}
public Object Send(Object msg) throws Exception {
if(!Open) throw new RuntimeException("unfulfilled precondition: Open");
Open = false;
	/*vars: [__TOKEN__:, outgoingMessage:List, __LOOP_VAR__:Boolean]*/

Object __TOKEN__ = null;

List outgoingMessage = null;

Boolean __LOOP_VAR__ = null;


	
{
String rest = msg.toString();
outgoingMessage = new ArrayList();
while(rest.length() > 0){
	if(rest.length() >= 5){
		outgoingMessage.add(rest.substring(0,5));
		rest = rest.substring(5);
	} else {
		outgoingMessage.add(rest);
		rest = "";
	}
}
} 
 

__LOOP_VAR__ = true;
do{
	/*vars: [m:]*/

Object m = null;



	m = outgoingMessage.remove(0);
 


  if(((Collection)outgoingMessage).size() == 0
){
    __TOKEN__ = new ArrayList();
((List)__TOKEN__).add(1);
((List)__TOKEN__).add(m);

  } else {
  	__TOKEN__ = new ArrayList();
((List)__TOKEN__).add(0);
((List)__TOKEN__).add(m);

  }
   


  new ObjectOutputStream(Receiver.getOutputStream()).writeObject(__TOKEN__);
  

	
  __LOOP_VAR__ = Integer.valueOf(0).equals(((List)__TOKEN__).get(0))
; 
}while(__LOOP_VAR__);

/*setLCV Transition (id: ID1426796440, name: Completed\n<<return()>>)*/


Open = true;

return __TOKEN__;

	
	

}
public Object Close() throws Exception {
if(!Open) throw new RuntimeException("unfulfilled precondition: Open");
Open = false;
	/*vars: [__TOKEN__:]*/

Object __TOKEN__ = null;


	
/*setLCV Transition (id: ID1426782523, name: Close\n<<service()>>\n<<return()>>)*/


Idle = true;

return __TOKEN__;

	
	

}

}
