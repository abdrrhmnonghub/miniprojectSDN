from mininet.net import Mininet
from mininet.node import RemoteController, OVSSwitch
from mininet.cli import CLI

def Topologi(topo=None, build=False):
    ryu_ip = '10.10.10.20'
    print(f'Menghubungkan ke Ryu di {ryu_ip}')
    c0= net.addController('c0', controller=RemoteController, ip=ryu_ip, port=6633)

    s1= net.addSwitch('s1', protocols='OpenFlow13')
    h1= net.addHost('h1')
    h2= net.addHost('h2')

    net.addLink(h1, s1)
    net.addLink(h2, s1)

    net.build()
    net.start()

    CLI(net)
    net.stop()

if __name__ == '__main__':
    Topologi()