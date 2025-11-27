#!/usr/bin/env python3
"""
QUANTUM EVOLUTION CORE - Main Entry Point
Budget: $896,000,000,000
"""

import asyncio
import logging
import signal
import sys
from contextlib import asynccontextmanager

from core.quantum_neural_core import QuantumNeuralCore, create_quantum_ai_personality
from distributed.kubernetes_cluster import KubernetesCluster
from monitoring.real_time_monitor import RealTimeEvolutionMonitor
from api.grpc_interface import GRPCServer
from api.rest_api import RESTAPIServer

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('quantum_evolution.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

class QuantumEvolutionCore:
    """Main controller for Quantum Evolution Core system"""
    
    def __init__(self):
        self.running = False
        self.components = {}
        self.performance_metrics = {}
        
    async def initialize(self):
        """Initialize all system components"""
        logger.info("🚀 Initializing Quantum Evolution Core - $896B System")
        
        try:
            # Initialize Kubernetes cluster
            self.components['kubernetes'] = KubernetesCluster()
            await self.components['kubernetes'].deploy_evolution_cluster(100)
            
            # Create AI personality
            elite_traits = {
                'quantum_intelligence': 0.9999,
                'evolution_speed': 0.99999,
                'computational_power': 1.0,
            }
            
            self.components['ai_personality'] = create_quantum_ai_personality(
                "OMEGA-PRIME", elite_traits
            )
            
            # Initialize monitoring
            self.components['monitor'] = RealTimeEvolutionMonitor(
                self.components['ai_personality']
            )
            
            # Initialize API servers
            self.components['grpc_server'] = GRPCServer(self.components['ai_personality'])
            self.components['rest_server'] = RESTAPIServer(self.components['ai_personality'])
            
            logger.info("✅ All components initialized successfully")
            
        except Exception as e:
            logger.error(f"❌ Initialization failed: {e}")
            raise
    
    async def start(self):
        """Start all system components"""
        logger.info("🎯 Starting Quantum Evolution Core")
        self.running = True
        
        # Start all async components
        tasks = [
            asyncio.create_task(self.components['ai_personality'].process_quantum_evolution()),
            asyncio.create_task(self.components['monitor'].start_monitoring()),
            asyncio.create_task(self.components['grpc_server'].start()),
            asyncio.create_task(self.components['rest_server'].start()),
            asyncio.create_task(self._system_health_check()),
        ]
        
        # Wait for all tasks to complete
        try:
            await asyncio.gather(*tasks)
        except Exception as e:
            logger.error(f"System error: {e}")
    
    async def _system_health_check(self):
        """Continuous system health monitoring"""
        while self.running:
            try:
                # Check component health
                health_status = await self._check_component_health()
                
                if not all(health_status.values()):
                    logger.warning("Some components are unhealthy")
                    await self._recover_components(health_status)
                
                await asyncio.sleep(1)  # Check every second
                
            except Exception as e:
                logger.error(f"Health check failed: {e}")
    
    async def _check_component_health(self) -> Dict[str, bool]:
        """Check health of all components"""
        health_status = {}
        
        for name, component in self.components.items():
            try:
                if hasattr(component, 'health_check'):
                    health_status[name] = await component.health_check()
                else:
                    health_status[name] = True
            except:
                health_status[name] = False
        
        return health_status
    
    async def stop(self):
        """Stop all system components"""
        logger.info("🛑 Stopping Quantum Evolution Core")
        self.running = False
        
        # Stop all components
        for name, component in self.components.items():
            if hasattr(component, 'stop'):
                await component.stop()
        
        logger.info("✅ System stopped successfully")

@asynccontextmanager
async def lifespan():
    """Application lifespan context manager"""
    core = QuantumEvolutionCore()
    
    try:
        await core.initialize()
        yield core
    finally:
        await core.stop()

async def main():
    """Main application entry point"""
    async with lifespan() as core:
        # Set up signal handlers
        loop = asyncio.get_running_loop()
        
        for sig in [signal.SIGTERM, signal.SIGINT]:
            loop.add_signal_handler(
                sig, 
                lambda: asyncio.create_task(core.stop())
            )
        
        # Start the system
        await core.start()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🎯 Quantum Evolution Core stopped by user")
    except Exception as e:
        print(f"❌ System failure: {e}")
        sys.exit(1)
