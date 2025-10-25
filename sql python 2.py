def room_exist(room_no):
    x="select * from rooms where ROOMID='{}';".format(room_no,)
    cur.execute(x)
    record=cur.fetchone()
    return record

def customer_exist(cust_no):
    sq="select * from customer where CUSTOMER_ID='{}';".format(cust_no)
    cur.execute(sq)
    record=cur.fetchone()
    return record

def room_booked(BOOK_ID):
    sql="select * from booking where BOOKID='{}';".format(BOOK_ID)
    cur.execute(sql)
    rec=cur.fetchone()
    return rec
def bill_booked(BILL_ID):
    sql="select * from billing where BILL_ID='{}';".format(BILL_ID)
    cur.execute(sql)
    rec=cur.fetchone()
    return rec
def roomtype():
   print(''' | CHARGES PER ROOM TYPE  |---->


  +----------------+-------------------+-----------------------+

         #| STUDIO -->Rs1000  |

         #| DOUBLE -->Rs2000  |

         #| TRIPLE -->Rs3000  |

         #| DELUX -->Rs3750  |

         #| SUPER DELUX -->Rs4000  |

         #| KING  -->Rs3500  |

         #| QUEEN -->Rs4000  |

         #| QUAD  -->Rs5000  |

         #| MINI SUITE -->Rs9000  |

         #| MATER SUITE -->Rs15000  |''')
   
def setting():

    print('''
  +-----------------CHANGE SETTING-----------------+
  ''')
    print('''
    *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *   *   *    *    *    *   *    *    *     *    *   *    *    *    *     *   *   *   *     *   *     *    *   *    *    *    **  *    **   *   *   *     *   *    *   *   *   *    *
  *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *  ''' )
    print("1.HOTEL PHONE NO")
    print("2.HOTEL EMAIL")         
    print("3.GST TAX")
    print("4.SERVICE TAX")
    FU=int(input("ENTER CHOICE 1-4"))
    fA=' '
    if FU==1:
        fA='PHONE_NO'
    elif FU==2:
        fA='EMAIL'
    elif FU==3:
        fA='GST_TAX'
    elif FU==4:
        fA='SERVICE_TAX'
    value=input("enter value")
    a="update setting set VALU_ES='{}'where FIELD_NAME='{}';".format(value,fA)
    cur.execute(a)
    mycon.commit()
    cur.execute("select * from setting")
    dat=cur.fetchall()
    for i in dat:
        print(dat)
    


def addroom():
    print('''
  +----------------ADD NEW ROOM-------------------+
''')
    print('''
    *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *   *   *    *    *    *   *    *    *     *    *   *    *    *    *     *   *   *   *     *   *     *    *   *    *    *    **  *    **   *   *   *     *   *    *   *   *   *    *
  *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    * ''')


    while True:
        ROOMID =input("ENTER ROOM ID:")
        ROOM_TYPE=input("ENTER ROOM TYPE(STUDIO/DELUX/SUPER DELUX/KING/QUEEN/MINI SUITE/MASTER SUIT):")
        ROOM_RENT=int(input("ENTER ROOM RENT"))
        ROOM_CAPACITY=int(input("ENTER ROOM CAPACITY:"))
        ROOM_BED=input("ENTER ROOM BED(SINGLE/DOUBLE/TRIPLE):")
        ROOM_STATUS='free'
        j="insert into rooms values('{}','{}','{}','{}','{}','FREE')".format(ROOMID,ROOM_TYPE,ROOM_RENT,ROOM_CAPACITY,ROOM_BED,ROOM_STATUS)
        result=room_exist(ROOMID)
        if result is None:
            cur.execute(j)
            mycon.commit()
        else:
            print(ROOMID,'ROOMID ALREADY EXISTS IN DATABASE')
        cur.execute("select * from rooms")
        dat=cur.fetchall()
        print(tabulate(dat,headers=['ROOMID','ROOM_TYPE','ROOM_RENT','ROOM_CAPACITY','ROOM_BED','ROOM_STATUS'],tablefmt='psql'))
        q=input("WANT TO ADD MORE RECORDS")
        if q not in 'yes':
            break
        


def add_customer():
    print('''
+-------------------------ADD CUSTOMER-----------------------------+
    ''')

    print('''
    *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *   *   *    *    *    *   *    *    *     *    *   *    *    *    *     *   *   *   *     *   *     *    *   *    *    *    **  *    **   *   *   *     *   *    *   *   *   *    *
  *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    * ''')
    

    while True:
        CUSTOMER_ID=input("'\n ENTER CUSTOMER ID")
        NAME=input("'\n ENTER CUSTOMER NAME")
        ADDRESS=input("'\n ENTER CUSTOMER ADDRESS")
        PHONENO=input("'\n ENTER CUSTOMER PHONENO")
        EMAIL=input("'\n ENTER CUSTOMER EMAIL")
        IDPROOF=input("'\n ENTER CUSTOMER ID(AADHAR CARD/PAASPORT/VOTERCARD/ID)")
        IDNO=input("'\n ENTER CUSTOMER ID NO")
        MALES=input("'\n ENTER NO OF MALES")
        FEMALES=input("'\n ENTER NO OF FEMALES")
        CHILDRENS=input("'\n ENTER NO OF CHILDRENS")
        ds="insert into customer values({},'{}','{}',{},'{}','{}',{},{},{},{}) ".format(CUSTOMER_ID,NAME,ADDRESS,PHONENO,EMAIL,IDPROOF,IDNO,MALES,FEMALES,CHILDRENS);
        reasult=customer_exist(CUSTOMER_ID)
        if reasult is None:
            cur.execute(ds)
            mycon.commit()
        else:
            print("customer id ", CUSTOMER_ID,'EXISTS IN OUR DATABASE')
        cur.execute("select * from customer")
        data=cur.fetchall()
        print(tabulate(data,headers=['CUSTOMER_ID','NAME','ADDRESS','PHONENO','EMAIL','IDPROOF','IDNO','MALES','FEMALES','CHILDRENS'],tablefmt='psql'))
        q=input("WANT TO ADD MORE RECORDS")
        if q not in 'yes':
            break

def MODIFY_ROOM():
    print('''+-----------------------MODIFY ROOM-----------------------+
''')
    print('''
    *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *   *   *    *    *    *   *    *    *     *    *   *    *    *    *     *   *   *   *     *   *     *    *   *    *    *    **  *    **   *   *   *     *   *    *   *   *   *    *
  *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    * ''')

    
    print("1.ROOM_TYPE")
    print("2.ROOM_RENT")
    print("3.ROOM_CAPACITY")
    print("4.ROOM_BED")                           
    D=int(input("enter choice from 1 -4"))
    l=' '
    if D==1:
        l='ROOM_TYPE'
    elif D==2:
        l="ROOM_RENT"
    elif D==3:
        l="ROOM_CAPACITY"
    elif D==4:
        l="ROOM_BED"
    else:
        print("ENTER CORRECT CHOICE")
    va=input("ENTER NEW VALUE")
    rono=int(input("ENTER ROOM ID"))
    v="UPDATE rooms SET "+l+" ='{}' WHERE ROOMID={};".format(va, rono,)
    cur.execute(v)
    mycon.commit()
    
def modifyCUSTOMER():
    print('''
+----------------------------MODIFY CUSTOMER--------------------------+
''')

    print('''
    *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *   *   *    *    *    *   *    *    *     *    *   *    *    *    *     *   *   *   *     *   *     *    *   *    *    *    **  *    **   *   *   *     *   *    *   *   *   *    *
  *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    * ''')
    
    print("1. NAME")
    print("2. ADDRESS")
    print("3. PHONENO")                         
    print("4. EMAIL")
    print("5. IDPROOF")
    print("6. IDNO")
    print("7. MALES")
    print("8. FEMALES")
    print("9.CHILDRENS")
    c=int(input("enter choice from 1 to 7"))
    f=''
    if c==1:
        f='NAME'
    elif c==2:
        f='ADDRESS'
    elif c==3:
        f='PHONENO'
    elif c==4:
        f='EMAIL'
    elif c==5:
        f='IDPROOF'
    elif c==6:
        f='IDNO'
    elif c==7:
        f='MALES'
    elif c==8:
        f='FEMALES'
    elif c==9:
        f='CHILDRENS'
    cno=input("enter customer id")
    value=input("enter value")
    a="update customer set "+f+"='{}'where CUSTOMER_ID={} ;".format(value,cno,)
    cur.execute(a)
    mycon.commit()
    
def room_booking():
    print('''
    +---------------------------------------ROOM BOOKING---------------------------------------+''')


    print('''
    *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *   *   *    *    *    *   *    *    *     *    *   *    *    *    *     *   *   *   *     *   *     *    *   *    *    *    **  *    **   *   *   *     *   *    *   *   *   *    *
  *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    * ''')
    

    BOOK_ID=input("ENTER BOOKING ID")              
    ROOM_ID=int(input("ENTER ROOM ID"))
    CUSTOMERID=input("ENTER CUSTORMER ID")
    CUSTO_NAME=input("ENTER NAME OF BOOKING")
    PHONNO=input("ENTER PHONE NO OF GUEST")
    GENDER=input("ENTER MALE OR FEMALE")
    CHECK_IN_DATE=input("ENTER DATE OF CHECK IN(YYYY-MM-DD)")
    CHECK_OUT_DATE=input("ENTER DATE OF CHECK OUT(YYYY-MM-DD)")
    ADVANCE=input("ENTER ADVANCE AMOUNT")
    sa="insert into booking values ('{}','{}','{}','{}','{}','{}','{}','{}','{}')".format(BOOK_ID,ROOM_ID,CUSTOMERID,CUSTO_NAME,PHONNO,GENDER,CHECK_IN_DATE,CHECK_OUT_DATE,ADVANCE)
    sw="update rooms SET  ROOM_STATUS='{}' where ROOMID='{}';".format('occupied',ROOM_ID)
    result=room_booked(BOOK_ID)
    result1=room_exist(ROOM_ID )
    result2=customer_exist(CUSTOMERID)
    if result is  None :
        if  result2 is not None  :
            if result1[5]=='FREE' :         
                cur.execute(sa)
                cur.execute(sw)
                mycon.commit()
                print("room no",ROOM_ID, "is booked for customer id", CUSTOMERID)
                cur.execute("select * from booking")
                print(cur.fetchall())
                
        if result1[5]=='occupied':
            print('ROOM IS NOT AVAILABLE FOR BOOKING')
            
        if result2 is None:
            print("CUSTOMER DOES NOT EXIST")
    
def search_rooms():
    print('''
   +---------------------------------SEARCH ROOMS----------------------------------+
   ''')
    
    print('''
    *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *   *   *    *    *    *   *    *    *     *    *   *    *    *    *     *   *   *   *     *   *     *    *   *    *    *    **  *    **   *   *   *     *   *    *   *   *   *    *
  *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    * ''')
    
    
    ro=input("ENTER ROOM ID")
    k="select * from rooms where ROOMID="+ro+";"
    cur.execute(k)
    po=cur.fetchone()
    print("ROOM STATUS")
    print('-'*120)
    print("ROOM TYPE:",po[1])
    print("ROOM RENT:",po[2])
    print("ROOM CAPACITY:",po[3])
    print("ROOM BED:",[4])
    
def search_customer():

    print('''
   +--------------------------------------SEARCH CUSTOMER-------------------------------+
   ''')

    print('''
    *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *   *   *    *    *    *   *    *    *     *    *   *    *    *    *     *   *   *   *     *   *     *    *   *    *    *    **  *    **   *   *   *     *   *    *   *   *   *    *
  *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    * ''')

    ci=int(input("ENTER CUSTOMER ID"))
    lo="select * from customer where CUSTOMER_ID='{}';".format(ci)
    cur.execute(lo)
    pr=cur.fetchone()
    print("CUSTOMER STATUS")
    print("-"*120)
    print("CUSTOMER NAME",pr[1])
    print("CUSTOMER ADDRESS",pr[2])
    print("CUSTOMER PHONE NO",pr[3])
    print("CUSTOMER EMAIL",pr[4])
    print("CUSTOMER ID PROOF ",pr[5])
    print("CUSTOMER ID NO",pr[6])
    print("NO OF MALES",pr[7])
    print("NO OF FEMALES",pr[8])
    print("NO OF CHILDRENS",pr[9])

def search_booking():

    print('''
   +--------------------------------------SEARCH BOOKING-------------------------------+
   ''')

    print('''
    *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *   *   *    *    *    *   *    *    *     *    *   *    *    *    *     *   *   *   *     *   *     *    *   *    *    *    **  *    **   *   *   *     *   *    *   *   *   *    *
  *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    * ''')

    
    bi=int(input("ENTER BOOKING ID"))
    pq="select * from booking where BOOKID='{}'".format(bi,)
    cur.execute(pq)
    pw=cur.fetchone()
    print("BOOKING STATUS")
    print("-"*120)
    print("ROOMID",pw[1])
    print("customer id ",pw[2])
    print("customer name",pw[3])
    print("phone no",pw[4])
    print("gender",pw[5])
    print("check in date",pw[6])
    print("check out date",pw[7] )
    print("advance",pw[8])
    print("room type",pw[9])
    
def search_menu():

    print('''
   +--------------------------------------SEARCH CUSTOMER-------------------------------+
   ''')

    print('''
    *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *   *   *    *    *    *   *    *    *     *    *   *    *    *    *     *   *   *   *     *   *     *    *   *    *    *    **  *    **   *   *   *     *   *    *   *   *   *    *
  *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    * ''')


          
    print("search menu")
    print("-"*120)
    print("1. FOR SEACRHING ROOM")
    print("2. FOR SEARCHING CUSTOMER DETAILS")
    print("3. FOR SEARCHING BOOKING DETAILS")
    xz=int(input("ENTER CHOICE 1-4"))
    if xz==1:
        search_rooms()
    elif xz==2:
        search_customer()
    elif xz==3:
        search_booking()
    elif xz==4:
        print("")
        
def roomrent():


    print('''
   +--------------------------------------ROOM RENT-------------------------------+
   ''')

    print('''
    *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *   *   *    *    *    *   *    *    *     *    *   *    *    *    *     *   *   *   *     *   *     *    *   *    *    *    **  *    **   *   *   *     *   *    *   *   *   *    *
  *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    * ''')
    print('-'*120)
    print("ROOM RENT")
    bp=input(" ENTER BILLING ID")
    bo=input(" ENTER BOOKING ID")
    n=int(input("ENTER NO OF NIGHTS U WANT TO STAY"))
    print(''' | CHARGES PER ROOM TYPE  |---->


  +----------------+-------------------+-----------------------+''')

    print ("1. STUDIO -->Rs1000  ")

    print  ("2. DOUBLE -->Rs2000  ")

    print  ("3.TRIPLE -->Rs3000  ")
    
    print ("4. DELUX -->Rs3750  ")

    print  ("5.  SUPER DELUX -->Rs4000  ")

    print  ("6. KING  -->Rs3500  ")

    print  ("7.  QUEEN -->Rs3000  ")

    print  ("8.  QUAD  -->Rs4000  ")

    print  ("9.  MINI SUITE -->Rs9000  ")

    print  ("10.  MASTER SUITE -->Rs15000  ")
    s=' '
    lui=' '
    cu=int(input("enter choice from 1-10"))
    result=bill_booked(bp)
    if result is None:
        if cu==1:
            print("u have opted studio")
            lui='studio'
            s=1000*n
            print(s)
        elif cu==2:
            print("you have opte for double")
            lui='double'
            s=2000*n
        elif cu==3:
            print("you have opte for triple")
            lui='triple'
            s=3000*n
        elif cu==4:
            print("you have opte for delux")
            lui='delux'
            s=3750*n
        elif cu==5:
            print("you have opte for super delux")
            lui='super delux'
            s=4000*n
        elif cu==6:
            print("you have opte for king")
            lui='king'
            s=3500*n
        elif cu==7:
            print("you have opte for queen")
            lui='queen'
            s=300*n
        elif cu==8:
            print("you have opte for quad")
            lui='quad'
            s=4000*n
        elif cu==9:
            print("you have opte for mini suite")
            lui='mini suite'
            s=9000*n
        elif cu==10:
            print("you have opte for master suite")
            lui='master suite'
            s=1500*n
    print("your room charge is",s)
    print('''1.WATER -->Rs20
            2.TEA/COFFEE -->Rs50 
            3.BREAKFAST COMBO -->Rs250  
             4. LUNCH COMBO -->Rs1000  
         5. DINNER COMBO -->Rs1500  
  ''')
    uo=' '
    up=int(input("ENTER CHOICE 1 -5"))
    qp=int(input("enter quantity"))
    result=bill_booked(bp)
    if result is None:
        if up==1:
            print('WATER -->Rs20')
            uo=20*qp
        elif up==2:
            print(' TEA/COFFEE -->Rs50 ')
            uo=50*qp
        elif up==3:
            print(' BREAKFAST COMBO -->Rs250  ')
            uo=250*qp
        elif up==4:
            print(' LUNCH COMBO -->Rs1000  ')
            uo=1000*qp
        elif up==5:
            print(' DINNER COMBO -->Rs1500 ' )
            uo=1500*qp
        
    print("YOUR RESTAURENT BILL IS",uo)
    print("YOUR TOTAL BILL IS", uo+s)
    
def showroom_status():

    print('''
   +--------------------------------------ROOM STATUS-------------------------------+
   ''')

    print('''
    *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *   *   *    *    *    *   *    *    *     *    *   *    *    *    *     *   *   *   *     *   *     *    *   *    *    *    **  *    **   *   *   *     *   *    *   *   *   *    *
  *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    * ''')
    rw="select * from rooms ;"
    cur.execute(rw)
    da=cur.fetchall()
    print(tabulate(da,headers=['ROOMID','ROOM_TYPE','ROOM_RENT','ROOM_CAPACITY','ROOM_BED','ROOM_STATUS'],tablefmt='psql'))


def showcustomer_status():

    print('''
   +-------------------------------------CUSTOMER STATUS-------------------------------+
   ''')

    print('''
    *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *   *   *    *    *    *   *    *    *     *    *   *    *    *    *     *   *   *   *     *   *     *    *   *    *    *    **  *    **   *   *   *     *   *    *   *   *   *    *
  *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    * ''')
    rpo="select * from customer ;"
    cur.execute(rpo)
    dao=cur.fetchall()
    print(tabulate(dao,headers=['CUSTOMER_ID','NAME','ADDRESS','PHONENO','EMAIL','IDPROOF','IDNO','MALES','FEMALES','CHILDRENS'],tablefmt='psql'))

def show_bookingstatus():

    print('''
   +--------------------------------------BOOKING STATUS-------------------------------+
   ''')

    print('''
    *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *   *   *    *    *    *   *    *    *     *    *   *    *    *    *     *   *   *   *     *   *     *    *   *    *    *    **  *    **   *   *   *     *   *    *   *   *   *    *
  *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    * ''')
    rwq="select * from booking;"
    cur.execute(rwq)
    dqt=cur.fetchall()
    print(tabulate(dqt,headers=['BOOK_ID','ROOM_ID','CUSTOMERID','PHONNO','GENDER','CHECK_IN_DATE','CHECK_OUT_DATE','ADVANCE'],tablefmt='psql'))


def show_all():

    print('''
   +--------------------------------------SHOW ALL-------------------------------+
   ''')

    print('''
    *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    *   *   *    *    *    *   *    *    *     *    *   *    *    *    *     *   *   *   *     *   *     *    *   *    *    *    **  *    **   *   *   *     *   *    *   *   *   *    *
  *  *   *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *    *     *    *   *   *   *    *    *    *    *   *    *    *    *    *    *    *   *    *    *   *   *   *   *    *   *
 *   *   *   *   *   *    *    *    *   *    *   *     *   *    *    *     *   *    *    *    *    *    *    *   *   *    *    *    *    *    *   *    *    *    *   *    *     *   *   *    *   *    *  *    *   *    *
   *   *   *   *    *   *    *    * ''')
    
    print("ENTER 1. FOR ROOM RECORD")
    print("ENTER 2 FOR CUSTOMER RECORD")
    print(" ENTER 3 FOR BOOKING RECORD")
    qw=int(input("ENTER CHOICE "))
    if qw==1:
        showroom_status()
    elif qw==2:
        showcustomer_status()
    elif qw==3:
        show_bookingstatus()

from tabulate import tabulate
import mysql.connector

mycon = mysql.connector.connect(host="samarths-MacBook-Air.local",
                              user="root",
                              password="Tanu#8382")


cur=mycon.cursor()
datab=input("ENTER DATABSE NAME")
cur.execute("create database  IF NOT EXISTS " +datab+";")
cur.execute("use hotel")
h="create table IF NOT EXISTS rooms(ROOMID int NOT NULL PRIMARY KEY, ROOM_TYPE varchar (100),ROOM_RENT int,ROOM_CAPACITY int,ROOM_BED varchar(100),ROOM_STATUS varchar(100) );"
cur.execute(h)
d="create table IF NOT EXISTS customer(CUSTOMER_ID int NOT NULL PRIMARY KEY,NAME varchar(100),ADDRESS varchar (100),PHONENO int,EMAIL varchar (100), IDPROOF varchar (100), IDNO int ,MALES int , FEMALES int , CHILDRENS int);"
cur.execute(d)
y="create table IF NOT EXISTS booking ( BOOKID int NOT NULL PRIMARY KEY ,ROOM_ID int NOT NULL  , CUSTOMERID int NOT NULL,CUSTO_NAME varchar(100) ,PHONNO int , GENDER varchar (100),CHECK_IN_DATE date, CHECK_OUT_DATE date, ADVANCE_AMOUNT int);"
cur.execute(y)
uy="create table IF NOT EXISTS setting(id int, FIELD_NAME varchar (100), VALU_ES varchar(100));"
cur.execute(uy)
wq="insert into setting values(1,'hotel name','STAR LIGHT HOTEL'),(2,'ADDRESS','viraj vihar lucknow'),(3,'PHONE_NO','4354567576'),(4,'EMAIL','srfvdvdfv'),(5,'GST_RATE','30'),(6,'SERVICE_TAX','20');"
cur.execute(wq)
print("++----------------------------------------------WELCOME TO STAR LIGHT HOTEL--------------------------------------------------------++")

print('''OUR PRICE BREAKUP-->
  +----------------+-------------------+-----------------------+
        | CHARGES PER ROOM TYPE  |---->
  +----------------+-------------------+-----------------------+
         #| STUDIO -->Rs1000  |
         #| DOUBLE -->Rs2000  |
         #| TRIPLE -->Rs3000  |
         #| DELUX -->Rs3750  |
         #| SUPER DELUX -->Rs4000  |
         #| KING  -->Rs3500  |
         #| QUEEN -->Rs300  |
         #| QUAD  -->Rs4000  |
         #| MINI SUITE -->Rs9000  |
         #| MASTER SUITE -->Rs15000  |

  +----------------+-------------------+-------------------------+''')
print('''
  +----------------+-------------------+------------------------+
         | RESTAURANT MENU  | -->
  +----------------+-------------------+-------------------------+
         #| WATER -->Rs20  |
         #| TEA/COFFEE -->Rs50 |
         #| BREAKFAST COMBO -->Rs250  |
         #| LUNCH COMBO -->Rs1000  |
         #| DINNER COMBO -->Rs1500  |
  +----------------+-------------------+------------------------+
  ''')
    
        
print("ENTER 1 FOR ADDING ROOM")
print("ENTER 2 TO ADD GUEST AND ENTER CUSTOMER DETAILS")
print("ENTER 3 FOR ROOM MODIFICATION")
print("ENTER 4 TO MODIFY CUSTOMER INFORMATION")
print("ENTER 5 FOR ROOM BOOKING")
print("ENTER 6 FOR SEARCH MENU")
print("ENTER 7 FOR BILLING")
print("ENTER 8 FOR ALL RECORDS")
print("ENTER 9 FOR SETTINGS")



while True:    
    ch=int(input("enter choice"))
    if ch==1:
        addroom()
    elif ch==2:
        add_customer()
    elif ch==3:
        MODIFY_ROOM()
    elif ch==4:
        modifyCUSTOMER()
    elif ch==5:
        room_booking()
    elif ch==6:
        search_menu()
    elif ch==7:
        roomrent()
    elif ch==8:
        show_all()
    elif ch==9:
        setting()
  
        
    
        









