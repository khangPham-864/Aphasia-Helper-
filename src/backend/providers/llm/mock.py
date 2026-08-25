from contracts.transformation import (
    BulletPoint,
    ModelTransformationOutput,
    TransformedBlock,
    TransformationRequest,
)


class MockLLMProvider:
    async def transform(
        self,
        request: TransformationRequest,
    ) -> ModelTransformationOutput:
        transformed_blocks = [
            TransformedBlock(
                block_id=block.block_id,
                headline="Integration Test",
                bullet_points=[
                    BulletPoint(
                        icon="[INFO]",
                        text=block.text
                    )
                ],
                key_entities=[]
            )
            for block in request.blocks
        ]

        return ModelTransformationOutput(blocks=transformed_blocks)
