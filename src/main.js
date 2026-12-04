import * as THREE from 'three';
import './style.css';
const canvas=document.querySelector('#scene');
const renderer=new THREE.WebGLRenderer({canvas,antialias:true});
renderer.setPixelRatio(Math.min(devicePixelRatio,1.7));renderer.setSize(innerWidth,innerHeight);renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;renderer.outputColorSpace=THREE.SRGBColorSpace;renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.15;
const scene=new THREE.Scene();scene.background=new THREE.Color('#83def5');scene.fog=new THREE.Fog('#e8d6a6',34,115);
const camera=new THREE.PerspectiveCamera(57,innerWidth/innerHeight,.1,180);camera.position.set(0,5.3,9.6);camera.lookAt(0,1.3,-5);
scene.add(new THREE.HemisphereLight(0xdaf6ff,0xb47a43,2));
const sun=new THREE.DirectionalLight(0xffedc4,3.2);sun.position.set(-8,18,9);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);sun.shadow.camera.left=-18;sun.shadow.camera.right=18;sun.shadow.camera.top=25;sun.shadow.camera.bottom=-25;scene.add(sun);
const mat=(c,r=.82,m=0)=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m});
const sand=mat('#d9b77e'),tile=mat('#ead3a5'),edge=mat('#bd8e50'),stone=mat('#c99c63'),shade=mat('#a97848'),gold=mat('#f5bd28',.32,.55),blue=mat('#174e82'),cyan=mat('#2eb5b4'),white=mat('#fff0cf'),dark=mat('#64412c');
function box(w,h,d,m,x,y,z,p=scene){const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);o.position.set(x,y,z);o.castShadow=true;o.receiveShadow=true;p.add(o);return o}
function cyl(a,b,h,m,x,y,z,p=scene,n=12){const o=new THREE.Mesh(new THREE.CylinderGeometry(a,b,h,n),m);o.position.set(x,y,z);o.castShadow=true;o.receiveShadow=true;p.add(o);return o}
// Long tiled causeway, golden rails and repeating temple columns
box(10,.35,150,tile,0,-.22,-48);for(const x of [-4.7,4.7])box(.18,.12,150,gold,x,.02,-48);
for(let z=-120;z<12;z+=4){box(9.35,.035,.09,edge,0,-.015,z);for(const x of [-3.05,0,3.05])box(.035,.025,3.8,shade,x,-.005,z-1.9)}
for(const x of [-5.2,5.2]){box(.5,.6,150,sand,x,-.1,-48);for(let z=-118;z<8;z+=10){const g=new THREE.Group();g.position.set(x,0,z);scene.add(g);cyl(.48,.58,3.9,stone,0,2,0,g,10);cyl(.62,.48,.45,white,0,4.15,0,g,10);box(1.25,.38,1.15,edge,0,4.55,0,g);box(1,.13,1,gold,0,4.82,0,g);for(let k=-1;k<=1;k++)box(.08,2.7,.08,shade,k*.23,2,.51,g)}}
for(const x of [-3.7,3.7]){box(1.3,9,1.2,sand,x,4.4,-87);box(1.7,.6,1.5,edge,x,8.9,-87)}box(7.6,.7,1.4,edge,0,8.8,-87);box(1.1,7.5,1.3,stone,0,4.1,-87);
for(const side of [-1,1])for(let z=-8;z>-110;z-=12){box(.12,2.1,.08,gold,side*4.98,2.6,z);for(let j=0;j<4;j++)box(.06,.34,.06,shade,side*4.89,1.9+j*.48,z+.15)}
function palm(x,z){const g=new THREE.Group();g.position.set(x,0,z);scene.add(g);cyl(.18,.3,4,shade,0,2,0,g,7);for(let i=0;i<7;i++){const a=i*Math.PI*2/7;const leaf=box(.16,.08,2.6,mat('#398b55'),Math.sin(a)*1.05,4.05,Math.cos(a)*1.05,g);leaf.rotation.y=-a;leaf.rotation.x=-.3}}
palm(-7,-24);palm(7,-48);palm(-7,-72);palm(7,-96);
// Rounded Egyptian runner with striped nemes headdress and gold/ turquoise collar
const player=new THREE.Group();scene.add(player);player.position.set(0,0,3.2);
const skin=mat('#b87945'),hoodMat=blue;
cyl(.34,.43,.85,skin,0,1.45,0,player,12);cyl(.39,.45,.16,white,0,1.04,0,player,12);
const head=new THREE.Mesh(new THREE.SphereGeometry(.39,20,16),skin);head.position.set(0,2.12,0);head.castShadow=true;player.add(head);
const hood=new THREE.Mesh(new THREE.SphereGeometry(.49,20,16),hoodMat);hood.scale.set(1.04,1.12,.95);hood.position.set(0,2.28,-.05);hood.castShadow=true;player.add(hood);
for(let i=-3;i<=3;i++){const stripe=box(.055,.76,.045,i%2?gold:cyan,i*.12,2.18,.405,player);stripe.rotation.z=i*.035}
cyl(.51,.48,.11,gold,0,1.78,0,player,20);cyl(.47,.44,.1,cyan,0,1.69,0,player,20);
for(let i=0;i<5;i++)box(.72,.045,.045,i%2?gold:blue,0,1.67+i*.045,.42,player);
const skirt=new THREE.Mesh(new THREE.ConeGeometry(.52,.72,12),white);skirt.position.set(0,.79,0);skirt.castShadow=true;player.add(skirt);
for(const side of [-1,1]){const arm=cyl(.12,.14,.68,skin,side*.43,1.38,0,player,10);arm.rotation.z=side*.32;cyl(.145,.145,.13,gold,side*.55,1.08,0,player,12);const leg=cyl(.13,.16,.62,skin,side*.19,.28,0,player,10);leg.rotation.z=side*.08;box(.24,.13,.42,dark,side*.19,.06,.08,player)}
player.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}});
const lanes=[-2.35,0,2.35];let lane=1,running=false,paused=false,ended=false,speed=17,distance=0,coins=Number(localStorage.oudiCoins||0),runCoins=0,jumpV=0,sliding=0,spawnTimer=0,objects=[];
const coinEl=document.querySelector('#coins'),distEl=document.querySelector('#distance'),overlay=document.querySelector('#overlay'),titleEl=document.querySelector('#panelTitle'),textEl=document.querySelector('#panelText'),startBtn=document.querySelector('#startBtn');coinEl.textContent=coins;
function makeCoin(x,z){const g=new THREE.Group();const c=new THREE.Mesh(new THREE.TorusGeometry(.32,.105,10,20),gold);c.rotation.y=Math.PI/2;c.castShadow=true;g.add(c);g.position.set(x,1.35,z);scene.add(g);objects.push({kind:'coin',mesh:g,hit:false})}
function makeObstacle(x,z,type){const g=new THREE.Group();if(type===0){box(1.45,.85,.65,shade,0,.43,0,g);box(1.5,.12,.7,edge,0,.88,0,g)}else if(type===1){cyl(.53,.53,1.15,mat('#9c6039'),0,.58,0,g,12);for(let y=.15;y<1.1;y+=.28)cyl(.56,.56,.07,edge,0,y,0,g,12)}else{box(1.8,.28,.3,dark,0,1.5,0,g);for(const q of [-.7,.7])cyl(.08,.08,1.35,shade,q,.72,0,g,10)}g.position.set(x,0,z);scene.add(g);objects.push({kind:'obstacle',mesh:g,hit:false,type})}
function spawnRow(z){const chosen=Math.floor(Math.random()*3),type=Math.floor(Math.random()*3);makeObstacle(lanes[chosen],z,type);for(let i=0;i<3;i++)if(i!==chosen||Math.random()>.35)makeCoin(lanes[i],z-5-Math.random()*2)}
function clearObjects(){for(const o of objects)scene.remove(o.mesh);objects=[]}
function reset(){clearObjects();lane=1;player.position.x=0;player.position.y=0;distance=0;runCoins=0;speed=17;jumpV=0;sliding=0;spawnTimer=.5;ended=false;paused=false;distEl.textContent='0';coinEl.textContent=coins}
function showPanel(t,m,b){titleEl.textContent=t;textEl.textContent=m;startBtn.textContent=b;overlay.classList.remove('hidden')}
function start(){reset();running=true;overlay.classList.add('hidden')}
startBtn.addEventListener('click',()=>{if(ended||!running)start();else if(paused){paused=false;overlay.classList.add('hidden')}});
document.querySelector('#pauseBtn').addEventListener('click',()=>{if(!running)return;paused=!paused;if(paused)showPanel('اللعبة متوقفة','خذ نفسًا ثم أكمل مغامرتك.','استكمال');else overlay.classList.add('hidden')});
document.querySelector('#soundBtn').addEventListener('click',e=>{e.currentTarget.textContent=e.currentTarget.textContent==='♫'?'♪':'♫'});
function move(a){if(!running||paused||ended)return;if(a==='left')lane=Math.max(0,lane-1);if(a==='right')lane=Math.min(2,lane+1);if(a==='jump'&&player.position.y<.03)jumpV=9.3;if(a==='slide')sliding=.75}
document.querySelectorAll('[data-move]').forEach(b=>b.addEventListener('pointerdown',e=>{e.preventDefault();move(b.dataset.move)}));
let sx=0,sy=0;addEventListener('pointerdown',e=>{sx=e.clientX;sy=e.clientY});addEventListener('pointerup',e=>{const dx=e.clientX-sx,dy=e.clientY-sy;if(Math.max(Math.abs(dx),Math.abs(dy))<24)return;if(Math.abs(dx)>Math.abs(dy))move(dx>0?'right':'left');else move(dy<0?'jump':'slide')});
addEventListener('keydown',e=>{if(['ArrowLeft','a','A'].includes(e.key))move('left');if(['ArrowRight','d','D'].includes(e.key))move('right');if(['ArrowUp','w','W',' '].includes(e.key))move('jump');if(['ArrowDown','s','S'].includes(e.key))move('slide')});
const clock=new THREE.Clock();
function endGame(){running=false;ended=true;coins+=runCoins;localStorage.oudiCoins=coins;coinEl.textContent=coins;showPanel('انتهت الجولة!','جمعت '+runCoins+' عملة وقطعت '+Math.floor(distance)+' متر. جاهز لمحاولة جديدة؟','العب مرة أخرى')}
function animate(){requestAnimationFrame(animate);const dt=Math.min(clock.getDelta(),.04);
if(running&&!paused&&!ended){distance+=speed*dt*.45;speed=Math.min(26,17+distance*.012);distEl.textContent=Math.floor(distance);player.position.x=THREE.MathUtils.damp(player.position.x,lanes[lane],12,dt);
if(jumpV!==0){player.position.y+=jumpV*dt;jumpV-=22*dt;if(player.position.y<0){player.position.y=0;jumpV=0}}
if(sliding>0)sliding-=dt;player.rotation.z=THREE.MathUtils.damp(player.rotation.z,(lane-1)*-.07,8,dt);spawnTimer-=dt;if(spawnTimer<=0){spawnRow(-95);spawnTimer=Math.max(.72,1.18-distance*.0007)}
for(const o of objects){o.mesh.position.z+=speed*dt;if(o.kind==='coin'){o.mesh.rotation.y+=dt*2.8;o.mesh.position.y=1.35+Math.sin(performance.now()*.004+o.mesh.position.z)*.13}
const dx=Math.abs(o.mesh.position.x-player.position.x),dz=Math.abs(o.mesh.position.z-player.position.z);
if(!o.hit&&dx<.78&&dz<.85){o.hit=true;if(o.kind==='coin'){runCoins++;coinEl.textContent=coins+runCoins;scene.remove(o.mesh)}else if((o.type===2&&sliding>0)||(o.type!==2&&player.position.y>.65)){scene.remove(o.mesh)}else endGame()}}
objects=objects.filter(o=>o.mesh.position.z<9&&o.mesh.parent);
if(distance>300){distance=0;document.querySelector('#mission').textContent='المرحلة 2 · المعبد يزداد صعوبة'}}
renderer.render(scene,camera)}
animate();
function resize(){camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();renderer.setSize(innerWidth,innerHeight);renderer.setPixelRatio(Math.min(devicePixelRatio,1.7))}addEventListener('resize',resize);
