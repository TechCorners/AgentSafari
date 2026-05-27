from .product_discovery import ProductDiscoveryWorkflow
from .product_opportunity_mapping import ProductOpportunityMappingWorkflow
from .product_requirements_gathering import ProductRequirementsGatheringWorkflow
from .product_prioritization import ProductPrioritizationWorkflow
from .product_prototyping import ProductPrototypingWorkflow
from .product_launch import ProductLaunchWorkflow
from .product_growth import ProductGrowthWorkflow

WORKFLOWS = {
    "product-discovery-workflow": ProductDiscoveryWorkflow,
    "product-opportunity-mapping-workflow": ProductOpportunityMappingWorkflow,
    "product-requirements-gathering-workflow": ProductRequirementsGatheringWorkflow,
    "product-prioritization-workflow": ProductPrioritizationWorkflow,
    "product-prototyping-workflow": ProductPrototypingWorkflow,
    "product-launch-workflow": ProductLaunchWorkflow,
    "product-growth-workflow": ProductGrowthWorkflow,
}
