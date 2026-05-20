from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random

# গেমের গ্লোবাল ভেরিয়েবল
basket_x = 250  
fruit_x = random.randint(50, 450)  
fruit_y = 450  
score = 0

def draw_bezier_curve():
    # কী করছে: এটি ৪টি কন্ট্রোল পয়েন্ট ব্যবহার করে একটি প্যারামেট্রিক Bezier Curve (পাহাড়ের মতো বাঁকানো রেখা) আঁকছে।
    # কেন লাগছে: অ্যাসাইনমেন্টের ৪টি আবশ্যিক টেকনিকের অংশ হিসেবে ব্যাকগ্রাউন্ডে একটি কার্ভ ডিজাইন দেখানোর জন্য।
    # real world-এ এটা কোথায় দেখা যায়: ফন্ট ডিজাইন (Vector Fonts) এবং গাড়ি বা বিমানের থ্রিডি মডেলিংয়ে।
    glColor3f(0.2, 0.6, 0.2) # পাহাড়ের রঙ সবুজ
    glLineWidth(3)
    glBegin(GL_LINE_STRIP)
    
    # ৪টি কন্ট্রোল পয়েন্ট (পাহাড়ের শেপ ডিফাইন করার জন্য)
    p0 = [0, 100]
    p1 = [150, 250]
    p2 = [350, 250]
    p3 = [500, 100]
    
    # Bezier Curve ফর্মুলা দিয়ে পয়েন্ট জেনারেট করা
    t = 0.0
    while t <= 1.0:
        # 3rd degree Bezier polynomial equation
        x = (1-t)**3 * p0[0] + 3*(1-t)**2 * t * p1[0] + 3*(1-t) * t**2 * p2[0] + t**3 * p3[0]
        y = (1-t)**3 * p0[1] + 3*(1-t)**2 * t * p1[1] + 3*(1-t) * t**2 * p2[1] + t**3 * p3[1]
        glVertex2f(x, y)
        t += 0.02
    glEnd()

def draw_basket():
    # কী করছে: এটি চতুর্ভুজ (Quad) ব্যবহার করে নিচে একটি বাস্কেট বা বাটি আঁকছে।
    # কেন লাগছে: বাস্কেট না থাকলে প্লেয়ার ফলটি ক্যাচ করার কোনো ভিজ্যুয়াল অবজেক্ট পাবে না।
    # real world-এ এটা কোথায় দেখা যায়: যেকোনো 2D গেমের ক্যারেক্টার বা প্ল্যাটফর্ম তৈরিতে।
    glColor3f(0.0, 0.6, 1.0) 
    glBegin(GL_QUADS)
    glVertex2f(basket_x - 40, 20)
    glVertex2f(basket_x + 40, 20)
    glVertex2f(basket_x + 30, 50)
    glVertex2f(basket_x - 30, 50)
    glEnd()

def draw_fruit():
    # কী করছে: এটি নির্দিষ্ট কোঅর্ডিনেটে একটি চারকোনা ফল আঁকছে।
    # কেন লাগছে: এটিই হচ্ছে গেমের মূল টার্গেট অবজেক্ট যা উপর থেকে নিচে পড়বে।
    # real world-এ এটা কোথায় দেখা যায়: গেমের ড্রপিং অবজেক্ট বা এলিমেন্ট তৈরিতে।
    glColor3f(1.0, 0.0, 0.0) 
    glBegin(GL_QUADS)
    glVertex2f(fruit_x - 15, fruit_y - 15)
    glVertex2f(fruit_x + 15, fruit_y - 15)
    glVertex2f(fruit_x + 15, fruit_y + 15)
    glVertex2f(fruit_x - 15, fruit_y + 15)
    glEnd()

def update_game(value):
    global fruit_y, fruit_x, score
    
    # কী করছে: প্রতি মিলিগ্রামে ফলের Y পজিশন কমিয়ে ফলটিকে নিচে নামাচ্ছে (Translation)।
    # কেন লাগছে: ফলটিকে উপর থেকে নিচে পড়ার অ্যানিমেশন দেওয়ার জন্য এটি আবশ্যিক।
    # real world-এ এটা কোথায় দেখা যায়: গেম ইঞ্জিনের ফিজিক্স এবং অবজেক্ট মুভমেন্টে।
    fruit_y -= 5  

    if fruit_y <= 50:
        if basket_x - 40 <= fruit_x <= basket_x + 40:
            score += 1
            print(f"Score: {score}")
        
        fruit_y = 450
        fruit_x = random.randint(50, 450)

    glutPostRedisplay()
    glutTimerFunc(16, update_game, 0) 

def keyboard_input(key, x, y):
    global basket_x
    # কী করছে: কিবোর্ডের Left এবং Right Arrow কি চাপলে বাস্কেটের পজিশন পরিবর্তন করছে।
    # কেন লাগছে: প্লেয়ার যাতে কিবোর্ড দিয়ে বাস্কেট ডানে-বামে সরাতে পারে।
    # real world-এ এটা কোথায় দেখা যায়: যেকোনো পিসি গেমের কিবোর্ড কন্ট্রোল সিস্টেমে।
    if key == GLUT_KEY_LEFT and basket_x > 40:
        basket_x -= 20
    elif key == GLUT_KEY_RIGHT and basket_x < 460:
        basket_x += 20

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIdentity()
    
    draw_bezier_curve() # ব্যাকগ্রাউন্ডে কার্ভ আঁকা হচ্ছে
    draw_basket()
    draw_fruit()
    
    glutSwapBuffers()

def init():
    glClearColor(0.9, 0.9, 0.9, 1.0) 
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, 500, 0, 500) 
    glMatrixMode(GL_MODELVIEW)

glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"2D Fruit Catcher Game")
init()
glutDisplayFunc(display)
glutSpecialFunc(keyboard_input) 
glutTimerFunc(0, update_game, 0)
glutMainLoop()