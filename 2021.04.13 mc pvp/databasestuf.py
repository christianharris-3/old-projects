import mysql.connector as mysql
import time
class database:

    def __init__(self):        

        self.host = "5.133.180.245"
        self.db = "brocklebankc_mc pvp"
        self.user = "brocklebankc_pvpuser"
        self.password = "1234Password1234"
        # connect to MySQL server
        self.db_connection = mysql.connect(host=self.host, database=self.db, user=self.user, password=self.password)
        self.dbhandler = self.db_connection.cursor()
        print('connected')

    def send_packet(self,packet):
        if self.indb(packet[4]):
            self.updatedb(packet)
        else:
            self.insertdb(packet)
        
    def recieve_packet(self,name):
        sql = """SELECT players.xcord,
                players.ycord,
                players.zcord,
                players.name,
                col1.number,
                col2.number,
                col3.number
                
                FROM `players`
                INNER JOIN `player colours` col1
                    ON players.name=col1.name
                INNER JOIN `player colours` col2
                    ON players.name=col2.name
                INNER JOIN `player colours` col3
                    ON players.name=col3.name
                    
                WHERE players.name != %s
                and players.time > %s
                and col1.colour = 'r'
                and col2.colour = 'g'
                and col3.colour = 'b'
                """
        val = (name, time.time()-10)
        self.dbhandler.execute(sql, val)
        result = self.dbhandler.fetchall()
        print(result)

    def indb(self,name):
            sql = """SELECT * FROM `players`
                    WHERE name = %s"""
            val = name
            self.dbhandler.execute(sql, (val,))
            result = self.dbhandler.fetchall()
            print(result)
            return (len(result) > 0)

    def updatedb(self, packet):
        sql = """UPDATE `players`
                    SET xcord = %s, ycord = %s, zcord  = %s, direction = %s, time = %s
                    WHERE name = %s"""
        
        val = (packet[0], packet[1], packet[2], packet[3], time.time(), packet[4])
        print(val)
        self.dbhandler.execute(sql, val)        
        self.db_connection.commit()
        for a, b in enumerate(['r','g','b']):
            sql = """UPDATE `player colours`
                        SET number = %s
                        WHERE name = %s and colour = %s"""
            
            val = (packet[5+a],packet[4],b)
            self.dbhandler.execute(sql, val)        
            self.db_connection.commit()
            

    def insertdb(self, packet):
        sql = """INSERT INTO `players`
                    (xcord,ycord,zcord,direction,name,time) VALUES (%s,%s,%s,%s,%s,%s)"""
        val = packet[:5]
        val.append(time.time())
        print(val)
        self.dbhandler.execute(sql, val)        
        self.db_connection.commit()
        
        sql = """INSERT INTO `player colours`
                (`name`, `colour`, `number`)
                VALUES (%s, 'r', %s),
                (%s, 'g', %s),
                (%s, 'b', %s);"""
        val = (packet[4],packet[5],packet[4],packet[6],packet[4],packet[7])
        self.dbhandler.execute(sql, val)        
        self.db_connection.commit()
